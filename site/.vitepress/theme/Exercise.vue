<script setup>
import { computed, onBeforeUnmount, onMounted, ref, shallowRef } from 'vue'
import { withBase } from 'vitepress'
import { basicSetup } from 'codemirror'
import { indentWithTab } from '@codemirror/commands'
import { python } from '@codemirror/lang-python'
import { indentUnit, syntaxHighlighting } from '@codemirror/language'
import { EditorState, Prec } from '@codemirror/state'
import { EditorView, keymap } from '@codemirror/view'
import { classHighlighter } from '@lezer/highlight'
import { confetti } from './confetti.js'
import { practised } from './habit.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'

const props = defineProps({ name: String })
const LIMIT = 20000          // a run longer than this is almost always an endless loop
const TODO = 'Not written yet.'   // the message from runner.py
const key = `code:${props.name}`

const host = ref(null)
const files = shallowRef(null)
const state = ref('idle')    // idle, loading, running
const result = ref(null)
const problem = ref('')
const solved = ref(false)
const solution = ref(false)
let editor, worker, timer

const passed = computed(() => result.value?.tests.filter((t) => t.passed).length || 0)
const total = computed(() => result.value?.tests.length || 0)
const allPassed = computed(() => total.value > 0 && passed.value === total.value && !result.value.error)
const unfinished = computed(() => result.value?.tests.some((t) => t.message === TODO))
const readable = (name) => {
  const [, words, example] = name.match(/^test_(.+?)(?:\[(.+)\])?$/)
  const text = words.replace(/_/g, ' ')
  return text[0].toUpperCase() + text.slice(1) + (example ? ` (${example})` : '')
}

function makeWorker() {
  worker = new Worker(new URL('./python.worker.js', import.meta.url), { type: 'module' })
  worker.onmessage = ({ data }) => {
    if (data.type === 'started') {
      state.value = 'running'
      timer = setTimeout(() => stop('Stopped after 20 seconds. Is there a loop that never ends? Check what makes your while loop finish.'), LIMIT)
    } else if (data.type === 'failed') {
      stop('Python could not be downloaded. Check your connection and try again.')
    } else if (data.type === 'result') {
      clearTimeout(timer)
      state.value = 'idle'
      result.value = data
      if (data.tests.some((t) => t.passed)) practised('')
      if (allPassed.value) {
        solved.value = true
        write(`solved:${props.name}`, true)
        confetti()
      }
    }
  }
  worker.onerror = () => stop('Python could not start in this browser. Try a newer browser, or run the exercise on a computer.')
}

function run() {
  if (state.value !== 'idle' || !files.value) return
  problem.value = ''
  result.value = null
  state.value = 'loading'
  if (!worker) makeWorker()
  const { test, helper } = files.value
  worker.postMessage({ name: props.name, code: editor.state.doc.toString(), test, helper })
}

function stop(message = 'Stopped.') {
  clearTimeout(timer)
  worker?.terminate()
  worker = null
  state.value = 'idle'
  problem.value = message
}

function reset() {
  if (!confirmReset.value) { confirmReset.value = true; return }
  editor.dispatch({ changes: { from: 0, to: editor.state.doc.length, insert: files.value.starter } })
  confirmReset.value = false
  result.value = null
}
const confirmReset = ref(false)

onMounted(async () => {
  solved.value = read(`solved:${props.name}`, false)
  try {
    const answer = await fetch(withBase(`/exercises-data/${props.name}.json`))
    files.value = await answer.json()
  } catch {
    problem.value = 'The exercise could not be loaded. Check your connection and reload the page.'
    return
  }
  editor = new EditorView({
    parent: host.value,
    state: EditorState.create({
      doc: read(key, null) ?? files.value.starter,
      extensions: [
        Prec.highest(keymap.of([{ key: 'Mod-Enter', run: () => { run(); return true } }])),
        basicSetup,
        keymap.of([indentWithTab]),
        indentUnit.of('    '),
        python(),
        innerWidth < 700 ? EditorView.lineWrapping : [],
        syntaxHighlighting(classHighlighter),
        EditorView.contentAttributes.of({ 'aria-label': 'Your Python code', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false' }),
        EditorView.updateListener.of((u) => {
          if (!u.docChanged) return
          confirmReset.value = false
          write(key, u.state.doc.toString())
        }),
      ],
    }),
  })
})
onBeforeUnmount(() => { clearTimeout(timer); worker?.terminate(); editor?.destroy() })
</script>

<template>
  <div class="exercise">
    <p v-if="solved" class="solved">You have solved this one.</p>
    <div ref="host" class="editor" />
    <div class="demo-buttons">
      <button v-if="state === 'idle'" type="button" class="solid" :disabled="!files" @click="run">Run the tests</button>
      <button v-else type="button" class="solid" @click="stop()">Stop</button>
      <button type="button" class="quiet" :disabled="!files || state !== 'idle'" @click="reset">{{ confirmReset ? 'Yes, erase my code' : 'Start again' }}</button>
    </div>

    <div class="results" aria-live="polite">
      <p v-if="state === 'loading'">Getting Python ready. The first time takes a moment: it downloads about 11 MB, and your browser keeps it.</p>
      <p v-else-if="state === 'running'">Running your code...</p>
      <p v-else-if="problem"><strong>{{ problem }}</strong></p>
      <template v-else-if="result">
        <template v-if="result.error">
          <p><strong>Python could not read your code.</strong> The last line says what went wrong.</p>
          <pre>{{ result.error }}</pre>
        </template>
        <p v-else-if="allPassed" class="with-doel"><Doel quiet mood="cheer" :size="72" /><span><strong>All {{ total }} tests pass.</strong> Now explain in one sentence how it works, as if to a friend.</span></p>
        <p v-else class="with-doel"><Doel quiet :mood="passed ? 'happy' : 'think'" :size="72" /><span><strong>{{ passed }} of {{ total }} tests pass.</strong> {{ unfinished ? 'Write one function at a time, then run again.' : 'Read the first failing test, and work out its answer by hand.' }}</span></p>
        <ul>
          <li v-for="t in result.tests" :key="t.name" :class="t.passed ? 'pass' : t.message === TODO ? 'todo' : 'fail'">
            <span class="mark">{{ t.passed ? 'Pass' : t.message === TODO ? 'To do' : 'Fail' }}</span>
            <span>{{ readable(t.name) }}<pre v-if="t.message && t.message !== TODO">{{ t.message }}</pre></span>
          </li>
        </ul>
        <template v-if="result.printed"><p><strong>Your code printed:</strong></p><pre>{{ result.printed }}</pre></template>
      </template>
      <p v-else>Replace each <code>raise NotImplementedError</code> line with your code, then run the tests. Your code is saved in this browser. Use <code>print()</code> to look inside.</p>
    </div>

    <details v-if="files"><summary>See the tests</summary><pre class="code">{{ files.test }}</pre></details>
    <details v-if="files" @toggle="solution = $event.target.open">
      <summary>See a solution</summary>
      <p>Try for 45 minutes first. If you look, close it, wait a day and write it again from memory.</p>
      <pre v-if="solution" class="code">{{ files.solution }}</pre>
    </details>
  </div>
</template>
