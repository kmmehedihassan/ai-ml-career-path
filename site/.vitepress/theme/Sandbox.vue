<script setup>
// A place to write and run any Python or SQL. Used on its own page and beside lessons.
import { computed, nextTick, onBeforeUnmount, onMounted, ref, shallowRef, watch } from 'vue'
import { withBase } from 'vitepress'
import { createEditor } from './editor.js'
import { EXAMPLES } from './examples.js'
import { practised } from './habit.js'
import { run as runPython, stop } from './python.js'
import { fromLink, request, toLink } from './sandbox.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'
import Keys from './Keys.vue'
import Steps from './Steps.vue'

const props = defineProps({ beside: Boolean })
const LIMIT = 60
const groups = [...new Set(EXAMPLES.map((e) => e.group))].map((name) => ({ name, items: EXAMPLES.filter((e) => e.group === name) }))
const TABLES = [['employees', 'id, name, department, salary'], ['customers', 'id, name, city'], ['orders', 'id, customer_id, order_date, amount']]

const host = ref(null)
const screen = ref(null)
const answerBox = ref(null)
const out = ref(null)
const mode = ref('python')
const earlier = ref('')        // code from the lesson that runs first
const note = ref('')           // where this code came from, or what to try
const before = shallowRef(null) // what was here, in case the person wants it back
const files = ref([])          // programs the person has saved
const current = ref('')        // the name of the open one
const chosen = ref('')
const naming = ref(false)
const newName = ref('')
const message = ref('')
const link = ref('')

const state = ref('idle')      // idle, loading, running
const packages = ref('')
const text = ref('')
const result = shallowRef(null)
const problem = ref('')
const answer = ref('')
const atEnd = ref(true)         // while stepping, keep the ending for the last step
let editor, shell = false, slowly = false, answers = [], seed = 1, edited = false, ignore = false

const isSql = computed(() => mode.value === 'sql')
const mine = computed(() => files.value.filter((f) => f.mode === mode.value))
const waiting = computed(() => state.value === 'idle' && result.value?.needs_input)
const silent = computed(() => result.value && !text.value && !result.value.error && !result.value.pictures?.length && !result.value.needs_input)

const START = { python: EXAMPLES[0], sql: EXAMPLES.find((e) => e.mode === 'sql') }
const draft = (kind) => read(`sandbox:${kind}`, null) ?? START[kind].code

function clear() {
  text.value = ''; result.value = null; problem.value = ''; answers = []; message.value = ''; link.value = ''
  editor?.markLine(null)
}

const remember = () => write('sandbox:open', { mode: mode.value, earlier: earlier.value, note: note.value, current: current.value, edited, shell })

// Show other code. The code that was here can be brought back.
function load(next, { keep = true } = {}) {
  if (state.value !== 'idle') stop()
  const old = editor.text()
  before.value = keep && edited && old.trim() && old !== next.code ? { mode: mode.value, code: old, earlier: earlier.value, current: current.value, shell } : null
  mode.value = next.mode
  earlier.value = next.earlier || ''
  shell = Boolean(next.shell)
  note.value = next.note || ''
  current.value = next.current || ''
  chosen.value = ''
  naming.value = false
  clear()
  ignore = true
  editor.open(next.code, next.mode)
  ignore = false
  edited = false
  write(`sandbox:${next.mode}`, next.code)
  remember()
}

function pick() {
  const [kind, name] = [chosen.value.slice(0, 2), chosen.value.slice(2)]
  if (kind === 'e:') {
    const e = EXAMPLES.find((x) => x.id === name)
    load({ mode: e.mode, code: e.code, note: `Try this: ${e.task}` })
  } else if (kind === 'f:') {
    const f = files.value.find((x) => x.name === name && x.mode === mode.value)
    if (f) load({ ...f, current: f.name })
  }
}
function switchTo(kind) {
  if (kind !== mode.value) load({ mode: kind, code: draft(kind) }, { keep: false })
}

async function start(oneByOne = false) {
  if (state.value !== 'idle') return
  clear()
  slowly = oneByOne === true && !isSql.value
  seed = Math.floor(Math.random() * 1e9)
  await go()
}
async function go() {
  problem.value = ''
  state.value = 'loading'
  packages.value = ''
  editor.markLine(null)
  let fresh = true            // a program that asks a question is run again with the answer
  const job = isSql.value ? { kind: 'sql', code: editor.text() } : { kind: 'python', code: editor.text(), earlier: earlier.value, answers: [...answers], seed, slowly, shell }
  const done = await runPython(job, {
    limit: LIMIT,
    onStatus: (names) => { packages.value = names },
    onStarted: () => { state.value = 'running' },
    onText(more) {
      text.value = fresh ? more : text.value + more
      fresh = false
      nextTick(() => { if (screen.value) screen.value.scrollTop = screen.value.scrollHeight })
    },
  })
  state.value = 'idle'
  if (done.stopped) { problem.value = done.stopped; result.value = null; return }
  if (!navigator.onLine && done.error?.text.includes('ModuleNotFoundError')) done.error.hint = 'This library isn’t saved on your device yet. Connect to the internet and run it once. After that it works offline.'
  result.value = done
  nextTick(showOutput)
  atEnd.value = !done.steps || done.needs_input
  if (done.error?.line && !done.steps) editor.markLine(done.error.line)
  if (done.needs_input) { answer.value = ''; await nextTick(); answerBox.value?.focus(); return }
  if (edited && !done.error) practised('')
}
function stepLine(line) {
  if (line) editor.markLine(line, 'cm-next')
  else editor.markLine(result.value?.error?.line)
}
// On a phone the output is below the editor, so bring it into view.
function showOutput() {
  const box = out.value?.getBoundingClientRect()
  if (box && box.top > innerHeight - 140) out.value.scrollIntoView({ block: 'center' })
}
function reply() {
  answers.push(answer.value)
  go()
}

function saveFile() {
  const name = (naming.value ? newName.value : current.value).trim()
  if (!name) { naming.value = true; newName.value = ''; return }
  const file = { name, mode: mode.value, code: editor.text(), earlier: earlier.value, shell }
  files.value = [file, ...files.value.filter((f) => f.name !== name || f.mode !== mode.value)]
  write('sandbox:files', files.value)
  current.value = name
  naming.value = false
  edited = false
  remember()
  message.value = `Saved as ${name}, in this browser.`
}
function removeFile() {
  files.value = files.value.filter((f) => f.name !== current.value || f.mode !== mode.value)
  write('sandbox:files', files.value)
  message.value = `${current.value} is deleted. The code is still in the editor.`
  current.value = ''
  edited = true
  remember()
}
const whole = () => (earlier.value ? `${earlier.value.trimEnd()}\n\n${editor.text()}` : editor.text())

async function share() {
  link.value = location.origin + withBase('/sandbox') + toLink(mode.value, whole())
  try {
    await navigator.clipboard.writeText(link.value)
    message.value = 'Link copied. Anyone who opens it gets a copy of this code.'
  } catch {
    message.value = 'Copy this link. Anyone who opens it gets a copy of this code.'
  }
}
function download() {
  const a = document.createElement('a')
  const name = (current.value || 'practice').replace(/[^\p{L}\p{M}\p{N}_-]+/gu, '_')
  a.href = URL.createObjectURL(new Blob([whole()], { type: 'text/plain' }))
  a.download = `${name}.${isSql.value ? 'sql' : 'py'}`
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href), 1000)
  message.value = isSql.value ? 'Downloaded.' : 'Downloaded. On a computer, run it with: python ' + a.download
}
function merge() {
  const code = whole()
  earlier.value = ''
  remember()
  editor.replace(code)
}

function readHash() {
  const sent = fromLink(location.hash)
  const example = EXAMPLES.find((e) => location.hash === `#example=${e.id}`)
  if (sent) load({ ...sent, note: 'This code came from a link. Read it before you run it.' })
  else if (example) load({ mode: example.mode, code: example.code, note: `Try this: ${example.task}` })
  // Without this, reloading the page would throw away later changes.
  if (sent || example) history.replaceState(history.state, '', location.pathname)
}

onMounted(() => {
  files.value = read('sandbox:files', [])
  const last = read('sandbox:open', null)
  if (last) { mode.value = last.mode; earlier.value = last.earlier; note.value = last.note; current.value = last.current || ''; edited = last.edited; shell = Boolean(last.shell) }
  else note.value = `Try this: ${START.python.task}`
  editor = createEditor(host.value, {
    doc: draft(mode.value),
    language: mode.value,
    label: 'Your code',
    onRun: () => start(),
    onChange(code) {
      if (ignore) return
      if (result.value?.steps) clear()      // the steps belong to the old code
      if (!edited) { edited = true; remember() }
      write(`sandbox:${mode.value}`, code)
    },
  })
  if (!props.beside) { readHash(); addEventListener('hashchange', readHash) }
  watch(request, (next) => {
    if (!next) return
    request.value = null
    load(next)
    if (next.start) start(next.start === 'slowly')
  }, { immediate: true })
})
onBeforeUnmount(() => {
  removeEventListener('hashchange', readHash)
  if (state.value !== 'idle') stop()
  editor?.destroy()
})
</script>

<template>
  <div class="sandbox" :class="{ beside }">
    <div class="sandbox-write">
      <div class="sandbox-top">
        <div class="finder-row" role="radiogroup" aria-label="Language">
          <label v-for="[id, name] in [['python', 'Python'], ['sql', 'SQL']]" :key="id"><input type="radio" name="language" :value="id" :checked="mode === id" @change="switchTo(id)"><span>{{ name }}</span></label>
        </div>
        <select v-model="chosen" aria-label="Open a program" @change="pick">
          <option value="" disabled>{{ current || 'Open...' }}</option>
          <optgroup v-if="mine.length" label="My programs"><option v-for="f in mine" :key="f.name" :value="`f:${f.name}`">{{ f.name }}</option></optgroup>
          <optgroup v-for="g in groups" :key="g.name" :label="g.name"><option v-for="e in g.items" :key="e.id" :value="`e:${e.id}`">{{ e.title }}</option></optgroup>
        </select>
      </div>

      <p v-if="note" class="sandbox-note">{{ note }}</p>
      <p v-if="before" class="sandbox-small"><button type="button" class="linkish" @click="load(before, { keep: false })">Bring back what I had before</button></p>
      <p v-if="earlier" class="sandbox-small">The earlier code on that page runs first, so its names already exist. <button type="button" class="linkish" @click="merge">Show it in the editor</button></p>

      <div ref="host" class="editor" />
      <Keys :sql="isSql" @type="editor?.type($event)" />

      <div class="demo-buttons">
        <button v-if="state === 'idle'" type="button" class="solid" @click="start()">Run</button>
        <button v-else type="button" class="solid" @click="stop()">Stop</button>
        <button v-if="!isSql" type="button" class="quiet" :disabled="state !== 'idle'" @click="start(true)">Step through</button>
        <button type="button" class="quiet" @click="saveFile">Save</button>
        <button type="button" class="quiet" @click="share">Share</button>
        <button type="button" class="quiet" @click="download">Download</button>
        <button v-if="current" type="button" class="linkish" @click="removeFile">Delete {{ current }}</button>
      </div>
      <form v-if="naming" class="sandbox-name" @submit.prevent="saveFile">
        <label>Name <input v-model="newName" type="text" maxlength="40" placeholder="my first game"></label>
        <button type="submit" class="solid" :disabled="!newName.trim()">Save it</button>
      </form>
      <p class="sandbox-small" role="status">{{ message }}</p>
      <input v-if="link" class="sandbox-link" type="text" readonly :value="link" aria-label="Link to this code" @focus="$event.target.select()">
    </div>

    <div ref="out" class="sandbox-out">
      <p v-if="state === 'loading'" class="sandbox-state" role="status">{{ packages ? `Getting ${packages}...` : 'Getting Python ready. The first time takes a moment, then your browser keeps it.' }}</p>
      <p v-else-if="state === 'running' && !text" class="sandbox-state" role="status">Running...</p>

      <Steps v-if="result?.steps && !waiting" :steps="result.steps" :text="text" :too-long="!!result.too_long" :failed="!!result.error" @line="stepLine" @last="atEnd = $event" />
      <div v-else-if="text || waiting" ref="screen" class="screen" aria-label="What your program printed">
        <pre>{{ text }}</pre>
        <form v-if="waiting" @submit.prevent="reply">
          <input ref="answerBox" v-model="answer" type="text" autocomplete="off" autocapitalize="off" aria-label="Your program is asking. Type your answer">
          <button type="submit" class="solid">Enter</button>
        </form>
      </div>

      <div v-if="problem" class="with-doel"><Doel quiet mood="think" :size="72" /><span><strong>{{ problem }}</strong></span></div>

      <template v-if="result && atEnd">
        <img v-for="(p, i) in result.pictures" :key="i" class="sandbox-picture" :src="`data:image/png;base64,${p}`" :alt="`Chart ${i + 1} drawn by your program`">

        <div v-for="(t, i) in result.tables" :key="i" class="sandbox-rows" tabindex="0" role="region" :aria-label="`Result ${i + 1}`">
          <table>
            <thead><tr><th v-for="(c, n) in t.columns" :key="n">{{ c }}</th></tr></thead>
            <tbody><tr v-for="(r, n) in t.rows" :key="n"><td v-for="(v, m) in r" :key="m" :class="{ number: typeof v === 'number', nothing: v === null }">{{ v === null ? 'NULL' : v }}</td></tr></tbody>
          </table>
          <p>{{ t.more ? 'The first 100 rows.' : t.rows.length === 1 ? '1 row' : `${t.rows.length} rows` }}</p>
        </div>

        <div v-if="result.error" class="with-doel oops">
          <Doel quiet mood="think" :size="72" />
          <div>
            <p><strong>{{ result.error.earlier ? 'The earlier code on the page stopped.' : result.error.line ? `Line ${result.error.line} needs a look.` : 'That didn’t work yet.' }}</strong> {{ result.error.hint }}</p>
            <pre>{{ result.error.text }}</pre>
          </div>
        </div>
        <p v-else-if="result.too_much"><strong>Stopped: it printed too much to show.</strong> Is there a loop that never ends? Or print fewer lines.</p>
        <p v-else-if="isSql && !result.tables.length">{{ result.changed ? `${result.changed} rows changed. Add a SELECT to see the table.` : 'It ran. Add a SELECT to see some rows.' }} Every run starts with fresh tables.</p>
        <template v-else-if="result.steps" />
        <p v-else-if="silent && !isSql">It ran, and printed nothing. Use <code>print()</code> to see a value.</p>
        <p v-else-if="!waiting" class="sandbox-small">Finished in {{ result.seconds }} seconds.</p>
      </template>

      <div v-if="state === 'idle' && !result && !problem" class="with-doel"><Doel :size="84" /><span>Press <strong>Run</strong>. Then change one thing, guess what will happen, and run it again. Nothing can break.</span></div>

      <div v-if="isSql" class="sandbox-tables">
        <p><strong>Tables you can use</strong></p>
        <ul><li v-for="[name, columns] in TABLES" :key="name"><code>{{ name }}</code> {{ columns }}</li></ul>
      </div>
    </div>
  </div>
</template>
