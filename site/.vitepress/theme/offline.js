// Use the site without internet. public/sw.js answers requests from what is saved here.
import { reactive } from 'vue'
import { withBase } from 'vitepress'
import { run } from './python.js'
import { read, write } from './store.js'

export const offline = reactive({ checked: false, able: false, saved: null, latest: null, busy: false, done: 0, total: 0, problem: '', install: null, installed: false })
const list = async () => (await fetch(withBase(`/offline.json?at=${Date.now()}`), { cache: 'no-store' })).json()

// One dropped file should not end the whole download.
async function get(url) {
  for (let attempt = 1; ; attempt++) {
    try {
      const answer = await fetch(url, { signal: AbortSignal.timeout(30000) })
      if (answer.ok) return answer
      throw new Error(`${answer.status} ${url}`)
    } catch (error) {
      if (attempt === 4) throw error
      await new Promise((go) => setTimeout(go, attempt * 1500))
    }
  }
}

export async function startOffline() {
  addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); offline.install = e })
  addEventListener('appinstalled', () => { offline.install = null; offline.installed = true })
  offline.installed = matchMedia('(display-mode: standalone)').matches
  if (!('serviceWorker' in navigator) || !('caches' in window) || import.meta.env.DEV) { offline.checked = true; return }
  try {
    await navigator.serviceWorker.register(withBase('/sw.js'), { scope: withBase('/') })
    offline.able = true
    offline.saved = read('offline', null)
    offline.latest = await list()
    await tidy(offline.latest)
  } catch { /* no connection, or storage is blocked */ }
  offline.checked = true
}

// After an update, files of the old version are only taking up space.
async function tidy({ files }) {
  const keep = new Set(files.map((f) => new URL(withBase(`/${f}`), location.origin).href))
  const cache = await caches.open('site')
  for (const { url } of await cache.keys()) if (url.includes('/assets/') && !keep.has(url)) await cache.delete(url)
}

export async function saveAll() {
  offline.busy = true
  offline.problem = ''
  try {
    await navigator.serviceWorker.ready
    navigator.storage?.persist?.()
    const latest = await list()
    const cache = await caches.open('site')
    const waiting = []
    for (const file of latest.files) {
      const url = withBase(`/${file}`)
      // Files with a code in their name never change, so one copy is enough.
      if (!file.startsWith('assets/') || !(await cache.match(url))) waiting.push(url)
    }
    offline.total = waiting.length
    offline.done = 0
    await Promise.all(Array.from({ length: 6 }, async () => {
      while (waiting.length) {
        const url = waiting.pop()
        await cache.put(url, await get(url))
        offline.done++
      }
    }))
    await tidy(latest)
    // Starting Python once saves it too, with what the exercises need.
    const python = await run({ kind: 'python', code: 'import numpy, pytest', earlier: '', answers: [], seed: 1 }, { limit: 60 })
    if (python.stopped || python.error) throw new Error('python')
    offline.latest = latest
    offline.saved = { build: latest.build, at: Date.now() }
    write('offline', offline.saved)
  } catch (error) {
    offline.problem = error.name === 'QuotaExceededError' ? 'Your device has too little free space.' : 'The connection stopped. Press the button again, and it goes on from here.'
  }
  offline.busy = false
}

export async function removeAll() {
  await caches.delete('site')
  await caches.delete('python')
  offline.saved = null
  write('offline', null)
}
