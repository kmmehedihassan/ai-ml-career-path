<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import { withBase } from 'vitepress'
import { account, before, configured, leave, prepare, removeAccount, sendReset, signIn, signUp, sync, usesPassword, withGoogle } from './account.js'
import { dayKey, habit, load } from './habit.js'
import { copyOf, download, readAll } from './store.js'
import Doel from './Doel.vue'
import Tree from './Tree.vue'

const ready = ref(false)        // the login service is loaded, so a click can open Google at once
const isNew = ref(false)
const email = ref('')
const password = ref('')
const show = ref(false)
const busy = ref(false)
const problem = ref('')
const info = ref('')
const inApp = ref('')           // Google refuses to work inside other apps
const risk = ref(false)         // signing out now would lose something
const removing = ref(false)
const hasPassword = ref(false)
const old = ref(null)

const signedIn = computed(() => Boolean(account.user) && account.state !== 'signin')
const steps = computed(() => Object.values(habit.checks).reduce((n, list) => n + list.length, 0))
const ago = computed(() => (account.at ? new Date(account.at).toLocaleString('en', { weekday: 'short', hour: '2-digit', minute: '2-digit' }) : ''))
const STATES = {
  saved: () => `Everything is saved. Last time: ${ago.value}.`,
  saving: () => 'Saving...',
  waiting: () => 'Saving in a moment...',
  offline: () => 'No internet. Everything is safe on this device, and goes to your account when you are back online.',
  full: () => 'Your account is full. Delete some old programs in the sandbox. Everything is still safe on this device.',
  busy: () => 'Too many people are saving today. Everything is safe on this device, and we try again later.',
  problem: () => 'That didn’t work. Everything is safe on this device. Try “Save now” in a minute.',
}
const WORDS = {
  'auth/invalid-credential': 'That email and password don’t belong together. Check both, or press “I forgot my password”.',
  'auth/user-not-found': 'That email and password don’t belong together. Check both, or press “I forgot my password”.',
  'auth/email-already-in-use': 'This email already has an account. Sign in, or press “I forgot my password”.',
  'auth/invalid-email': 'That doesn’t look like an email address.',
  'auth/weak-password': 'Use at least 8 letters or numbers.',
  'auth/too-many-requests': 'Too many tries. Wait a few minutes, or ask for a new password.',
  'auth/network-request-failed': 'No connection. Check your internet and try again.',
  'auth/popup-blocked': 'Your browser blocked the Google window. Allow it, or use your email.',
  'auth/account-exists-with-different-credential': 'This email already has an account with a password. Sign in with that.',
  'auth/user-disabled': 'This account was closed.',
  'auth/user-mismatch': 'That was a different Google account. Choose the one you signed in with.',
}

async function attempt(action) {
  if (busy.value) return
  busy.value = true
  problem.value = ''
  info.value = ''
  try { await action() } catch (error) {
    // Closing the Google window is not a mistake.
    if (!/popup-closed|cancelled-popup/.test(error?.code)) problem.value = WORDS[error?.code] || 'Something went wrong. Please try again in a minute.'
  }
  busy.value = false
}
const google = () => attempt(async () => { await withGoogle(); arrived() })
function submit() {
  if (isNew.value && password.value.length < 8) { problem.value = WORDS['auth/weak-password']; return }
  attempt(async () => {
    await (isNew.value ? signUp : signIn)(email.value.trim(), password.value)
    password.value = ''
    arrived()
  })
}
async function arrived() {
  load()
  old.value = before()
  hasPassword.value = await usesPassword()
}
function forgot() {
  if (!email.value.trim()) { problem.value = 'Write your email above first.'; return }
  attempt(async () => {
    // Don't tell strangers who has an account here.
    try { await sendReset(email.value.trim()) } catch (error) { if (error?.code !== 'auth/user-not-found') throw error }
    info.value = 'If this email has an account with a password, a letter is on its way. Look in your spam folder too.'
  })
}
const signOut = (anyway) => attempt(async () => {
  risk.value = !(await leave(anyway))
  if (!risk.value) { load(); info.value = 'You are signed out, and this browser is empty. Your tree is safe in your account.' }
})
const remove = () => attempt(async () => {
  await removeAccount(password.value)
  password.value = ''
  removing.value = false
  info.value = 'Your account is deleted. What was on this device is still here.'
})
const save = (progress, name) => download(`${name}-${dayKey()}.json`, 'application/json', copyOf(progress))

watch([email, password], () => { problem.value = '' })

onMounted(async () => {
  load()
  old.value = before()
  const ua = navigator.userAgent
  inApp.value = /FBAN|FBAV|FB_IAB/.test(ua) ? 'Facebook' : /Instagram/.test(ua) ? 'Instagram' : /LinkedInApp/.test(ua) ? 'LinkedIn' : /; wv\)/.test(ua) ? 'another app' : ''
  if (!configured) return
  try { await prepare(); ready.value = true; if (account.user) hasPassword.value = await usesPassword() } catch { problem.value = WORDS['auth/network-request-failed'] }
})
</script>

<template>
  <div class="home account">
    <template v-if="!configured">
      <div class="today-hello"><Doel mood="think" :size="120" /><p class="bubble">I’m still building the nest.</p></div>
      <h1>Accounts open soon</h1>
      <p>Until then your progress is saved in this browser. You can <a :href="withBase('/today#keep-title')">save a copy</a> of it.</p>
    </template>

    <template v-else-if="signedIn">
      <div class="account-in">
        <div>
          <div class="today-hello"><Doel :mood="account.state === 'problem' ? 'think' : 'happy'" :size="120" /><p class="bubble">{{ account.state === 'offline' ? 'I keep everything in my nest until you are online.' : 'Your tree grows here, and on all your devices.' }}</p></div>
          <h1>Your account</h1>
          <p>You are signed in as <strong>{{ account.user.email }}</strong>.</p>
          <p class="account-state" :class="account.state" aria-live="polite">{{ STATES[account.state]() }}</p>
          <div class="demo-buttons">
            <a class="solid" :href="withBase('/today')">Go to Today</a>
            <button type="button" class="quiet" :disabled="account.state === 'saving'" @click="sync()">Save now</button>
            <button type="button" class="quiet" :disabled="busy" @click="signOut(false)">Sign out</button>
          </div>
          <div v-if="risk" class="account-risk" role="alert">
            <p><strong>Not everything is in your account yet.</strong> If you sign out now, this browser forgets the last changes.</p>
            <button type="button" class="quiet" @click="risk = false; sync()">Try to save again</button>
            <button type="button" class="linkish" @click="signOut(true)">Sign out anyway</button>
          </div>
        </div>
        <aside>
          <Tree :days="habit.days.length" :weeks="habit.weeks.length" :solved="habit.solved" />
          <p>{{ habit.days.length }} practice {{ habit.days.length === 1 ? 'day' : 'days' }}, {{ steps }} {{ steps === 1 ? 'step' : 'steps' }} ticked, {{ habit.solved }} {{ habit.solved === 1 ? 'exercise' : 'exercises' }} solved.</p>
        </aside>
      </div>
      <section aria-labelledby="your-data">
        <h2 id="your-data">Your data belongs to you</h2>
        <p>See <a :href="withBase('/privacy')">what we save, and who can see it</a>.</p>
        <div class="demo-buttons">
          <button type="button" class="quiet" @click="save(readAll(), 'career-path-progress')">Download everything</button>
          <button v-if="!removing" type="button" class="quiet" @click="removing = true">Delete my account</button>
        </div>
        <form v-if="removing" class="account-risk" @submit.prevent="remove">
          <p><strong>Delete your account for ever?</strong> Your progress disappears from our database at once, and nobody can bring it back. This device keeps its own copy.</p>
          <label v-if="hasPassword">Your password<input v-model="password" type="password" autocomplete="current-password" required></label>
          <p v-else>Google asks you to sign in once more, to be sure that it’s you.</p>
          <button type="submit" class="solid danger" :disabled="busy || !ready">Yes, delete it</button>
          <button type="button" class="linkish" @click="removing = false">Keep my account</button>
        </form>
        <p v-if="old" class="task-note">This device had its own progress before you signed in. It was added to your account. <button type="button" class="linkish" @click="save(old, 'before-sign-in')">Download how it was before</button></p>
      </section>
      <p v-if="problem" class="account-problem" role="alert">{{ problem }}</p>
    </template>

    <div v-else class="account-out">
      <div>
        <div class="today-hello"><Doel mood="happy" :size="120" /><p class="bubble">Sign in, and I carry your tree from phone to laptop.</p></div>
        <h1>{{ account.user ? 'Sign in again' : 'Keep your progress' }}</h1>
        <p v-if="account.user">You were signed in as <strong>{{ account.user.email }}</strong>. Everything you did since then is safe on this device, and is added when you sign in.</p>
        <p v-else>One free account saves your ticks, your code, your notes and your mango tree, on every device.</p>
        <ul class="account-facts">
          <li>What you already did in this browser <strong>comes with you</strong>.</li>
          <li>No account? <strong>The whole site works without one.</strong></li>
          <li>No ads and no emails from us, except to reset a password.</li>
        </ul>
      </div>
      <form class="account-form" @submit.prevent="submit">
        <h2>{{ isNew ? 'Create an account' : 'Sign in' }}</h2>
        <p v-if="inApp" class="account-app">You opened this inside {{ inApp }}, where Google doesn’t allow its login. Use your email here, or open this page in Chrome or Safari.</p>
        <template v-else>
          <button type="button" class="quiet account-google" :disabled="busy || !ready" @click="google">Continue with Google</button>
          <p class="account-or"><span>or with your email</span></p>
        </template>
        <label>Email<input v-model="email" type="email" autocomplete="email" required maxlength="200"></label>
        <label>Password<span class="account-password"><input v-model="password" :type="show ? 'text' : 'password'" :autocomplete="isNew ? 'new-password' : 'current-password'" required maxlength="200"><button type="button" class="linkish" :aria-pressed="show" @click="show = !show">{{ show ? 'Hide' : 'Show' }}</button></span></label>
        <p v-if="isNew" class="account-hint">At least 8 letters or numbers. Three random words are good. Don’t reuse the one from your email.</p>
        <p v-if="problem" class="account-problem" role="alert">{{ problem }}</p>
        <p v-if="info" class="account-info" role="status">{{ info }}</p>
        <button type="submit" class="solid" :disabled="busy || !ready">{{ busy ? 'One moment...' : isNew ? 'Create my account' : 'Sign in' }}</button>
        <p class="account-switch">
          <button type="button" class="linkish" @click="isNew = !isNew; problem = ''">{{ isNew ? 'I already have an account' : 'I’m new here' }}</button>
          <button v-if="!isNew" type="button" class="linkish" :disabled="busy || !ready" @click="forgot">I forgot my password</button>
        </p>
        <p v-if="isNew" class="account-hint">Read <a :href="withBase('/privacy')">what we save, and who can see it</a>. Under 16? Ask a parent first.</p>
      </form>
    </div>
  </div>
</template>
