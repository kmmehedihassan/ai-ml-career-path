// Accounts: progress is always saved in this browser first, and then copied to the account.
// So the site stays fast, works offline, and works without an account.
import { reactive } from 'vue'
import config from './account-config.js'
import { merge, same } from './merge.js'
import { onWrite, readAll, replaceAll } from './store.js'

export const configured = Boolean(config)
const KEY = 'career-path-account'        // who is signed in here, and what was last saved
const BEFORE = 'career-path-before'      // what was here before somebody signed in
const QUIET = 4000, PAUSE = 30000        // save 4 seconds after a change, but at most twice a minute

export const account = reactive({
  ready: false,
  user: null,          // { uid, email, name }
  state: 'saved',      // saved, saving, waiting, offline, signin, full, busy, problem
  at: 0,
  news: false,         // the account has something new that this page doesn't show yet
})

const get = (key) => { try { return JSON.parse(localStorage.getItem(key)) } catch { return null } }
const set = (key, value) => localStorage.setItem(key, JSON.stringify(value))
const tried = { at: 0 }
let cloud, timer, running

const load = () => (cloud ||= import('./cloud.js').catch((e) => { cloud = null; throw e }))
export const prepare = () => load()

// Take over what the account had. Only when a page opens: parts of the page remember
// what they read, and would write the old state back.
function takeOver() {
  const me = get(KEY)
  if (!me?.news) return
  const next = merge(me.base, readAll(), me.news)
  replaceAll(next)
  set(KEY, { ...me, base: me.news, news: null })
}

const DOOR = ['auth/user-token-expired', 'auth/user-disabled', 'auth/user-not-found', 'auth/invalid-user-token', 'permission-denied', 'unauthenticated', 'signin']
const stateOf = (code = '') => (DOOR.includes(code) ? 'signin' : code === 'too-large' ? 'full' : code === 'resource-exhausted' ? 'busy'
  : ['unavailable', 'unknown', 'slow'].includes(code) || code === 'auth/network-request-failed' || !navigator.onLine ? 'offline' : 'problem')

// A weak connection can keep us waiting for minutes. If the answer comes later after all, joining it again does no harm.
const inTime = (work) => Promise.race([work, new Promise((_, no) => setTimeout(() => no(Object.assign(new Error(), { code: 'slow' })), 20000))])

async function talk() {
  const me = get(KEY)
  if (!me) return
  account.state = 'saving'
  tried.at = Date.now()
  try {
    if (!navigator.onLine) throw Object.assign(new Error(), { code: 'unavailable' })
    const { current, exchange } = await load()
    const user = await current()
    if (user?.uid !== me.uid) throw Object.assign(new Error(), { code: 'signin' })
    const latest = await inTime(exchange((theirs) => {
      // An empty account means a new one, and never that everything was deleted.
      const next = merge(theirs ? me.base : null, readAll(), theirs || {})
      return { next, changed: !same(next, theirs) }
    }))
    // Things may have been ticked while we were talking.
    const here = readAll()
    const shown = same(merge(me.base, here, latest), here)
    set(KEY, { ...me, at: Date.now(), base: shown ? latest : me.base, news: shown ? null : latest })
    account.news = !shown
    account.at = Date.now()
    account.state = 'saved'
    if (!same(here, latest) && shown) soon()
  } catch (error) {
    account.state = stateOf(error?.code)
    if (account.state === 'problem') console.warn('Saving to the account failed:', error)
  }
}

// One at a time, also when the site is open in two tabs.
export function sync() {
  clearTimeout(timer)
  timer = null
  const locks = navigator.locks
  running ||= (locks ? locks.request('career-path-sync', talk) : talk()).finally(() => { running = null })
  return running
}
function soon() {
  if (!account.user || timer) return
  if (account.state === 'saved') account.state = 'waiting'
  timer = setTimeout(sync, Math.max(QUIET, PAUSE - (Date.now() - tried.at)))
}
const unsaved = () => { const me = get(KEY); return Boolean(me) && !same(readAll(), me.news || me.base || {}) }

// Runs before anything on the page reads its progress.
export function startAccount() {
  if (!configured) return
  try { takeOver() } catch { /* the device is full: the account still has everything */ }
  const me = get(KEY)
  account.user = me && { uid: me.uid, email: me.email, name: me.name }
  account.at = me?.at || 0
}
export function watchAccount() {
  account.ready = true
  if (!configured) return
  onWrite(soon)
  addEventListener('online', () => account.user && sync())
  addEventListener('offline', () => { if (account.user) account.state = 'offline' })
  document.addEventListener('visibilitychange', () => {
    if (!account.user) return
    if (document.hidden ? unsaved() : Date.now() - tried.at > 60000) sync()
  })
  addEventListener('storage', (e) => {
    // Somebody signed in or out in another tab.
    if (e.key === KEY && (e.newValue ? JSON.parse(e.newValue).uid : undefined) !== account.user?.uid) location.reload()
  })
  if (account.user) sync().then(() => { if (account.news && !touched) location.reload() })
}
// Nobody has done anything on this page yet, so showing it again disturbs nobody.
let touched = false
if (typeof window !== 'undefined') for (const type of ['pointerdown', 'keydown']) addEventListener(type, () => { touched = true }, { once: true, capture: true })

// After a sign-in: what was done here without an account is added to it.
async function welcome(user) {
  const old = get(KEY)
  const here = readAll()
  if (old && old.uid !== user.uid) replaceAll({})       // that was somebody else's progress
  else if (!old && Object.keys(here).length) try { set(BEFORE, here) } catch { /* full */ }
  const person = { uid: user.uid, email: user.email, name: user.displayName || '' }
  set(KEY, old?.uid === user.uid ? { ...old, ...person } : { ...person, base: null, news: null, at: 0 })
  account.user = person
  await sync()
  if (account.news) location.reload()
}
export const withGoogle = async () => welcome(await (await load()).withGoogle())
export const signIn = async (email, password) => welcome(await (await load()).signIn(email, password))
export const signUp = async (email, password) => welcome(await (await load()).signUp(email, password))
export const sendReset = async (email) => (await load()).sendReset(email)
export const usesPassword = async () => { const c = await load(); await c.current(); return c.usesPassword() }

// Sign out and empty this browser, so the next person doesn't see or inherit anything.
// Returns false if something isn't in the account yet. Then ask, and call again with `anyway`.
export async function leave(anyway = false) {
  if (!anyway) {
    await sync()
    if (account.state !== 'saved' || unsaved()) return false
  }
  clearTimeout(timer)
  try { await (await load()).leave() } catch { /* offline: this browser still forgets everything */ }
  forget()
  replaceAll({})
  return true
}
function forget() {
  localStorage.removeItem(KEY)
  localStorage.removeItem(BEFORE)
  account.user = null
  account.news = false
  account.state = 'saved'
}
// Delete the account for ever. What is in this browser stays here.
export async function removeAccount(password) {
  await running
  clearTimeout(timer)
  await (await load()).removeEverything(password)
  forget()
}
export const before = () => get(BEFORE)
