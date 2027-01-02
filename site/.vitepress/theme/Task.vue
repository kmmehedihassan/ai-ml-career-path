<script setup>
// A small task inside a lesson. It is solved when the program prints the goal.
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import { clean, sqlText } from '../../tasks.mjs'
import { confetti } from './confetti.js'
import { practised } from './habit.js'
import { run, stop } from './python.js'
import { read, write } from './store.js'
import { useWords } from './words.js'
import Doel from './Doel.vue'
import Keys from './Keys.vue'

const props = defineProps({ id: String, spec: String })
const { mode, starter, goal } = JSON.parse(decodeURIComponent(props.spec))
const words = useWords()
const host = ref(null)
const ready = ref(false)
const state = ref('idle')
const packages = ref('')
const output = ref('')
const result = ref(null)
const problem = ref('')
const solved = ref(false)
const changed = ref(false)
let editor

const right = computed(() => result.value && !result.value.error && clean(output.value) === clean(goal))
// Point at the first line that is different.
const difference = computed(() => {
  const mine = clean(output.value).split('\n')
  const want = clean(goal).split('\n')
  if (!output.value.trim()) return 'Your program printed nothing. Use print() to show the answer.'
  const at = want.findIndex((line, i) => line !== mine[i])
  if (at < 0) return 'The first lines are right, but it prints more than it should.'
  if (mine[at] === undefined) return `Line ${at + 1} is missing.`
  const only = mine[at].replace(/\s/g, '').toLowerCase() === want[at].replace(/\s/g, '').toLowerCase()
  return only ? `Line ${at + 1} is almost right. Look at the spaces and capital letters.` : `Look at line ${at + 1}.`
})

async function check() {
  if (state.value !== 'idle') return
  problem.value = ''
  result.value = null
  output.value = ''
  packages.value = ''
  state.value = 'loading'
  editor.markLine(null)
  const code = editor.text()
  const answer = await run(mode === 'sql' ? { kind: 'sql', code } : { kind: 'python', code, earlier: '', answers: [], seed: 1 }, {
    onStatus: (names) => { packages.value = names },
    onStarted: () => { state.value = 'running' },
    onText: (text) => { output.value += text },
  })
  state.value = 'idle'
  if (answer.stopped) { problem.value = answer.stopped; return }
  if (mode === 'sql' && answer.tables) output.value = sqlText(answer.tables)
  if (answer.needs_input) { problem.value = 'This task doesn’t need input(). Give the variable a value instead.'; return }
  result.value = answer
  if (answer.error?.line) editor.markLine(answer.error.line)
  if (right.value) {
    if (!solved.value) confetti()
    solved.value = true
    write(`task:${props.id}`, true)
    practised('')
  }
}
function reset() {
  editor.replace(starter)
  result.value = null
  problem.value = ''
}

onMounted(async () => {
  solved.value = read(`task:${props.id}`, false)
  const { createEditor } = await import('./editor.js')
  if (!host.value) return
  const saved = read(`task-code:${props.id}`, null)
  changed.value = saved !== null && saved !== starter
  editor = createEditor(host.value, {
    doc: saved ?? starter,
    language: mode,
    label: 'Your code for this task',
    onRun: check,
    onChange(code) {
      changed.value = code !== starter
      write(`task-code:${props.id}`, code)
    },
  })
  ready.value = true
})
onBeforeUnmount(() => { if (state.value !== 'idle') stop(); editor?.destroy() })
</script>

<template>
  <div class="task" :class="{ solved }">
    <p v-if="solved" class="task-solved">{{ words.solved }}</p>
    <div class="task-goal"><p>{{ mode === 'sql' ? 'It should show:' : words.shouldPrint }}</p><pre>{{ goal }}</pre></div>
    <div ref="host" class="editor"><pre v-if="!ready" class="task-wait">{{ starter }}</pre></div>
    <Keys :sql="mode === 'sql'" @type="editor?.type($event)" />
    <div class="demo-buttons">
      <button v-if="state === 'idle'" type="button" class="solid" :disabled="!ready" @click="check">{{ words.check }}</button>
      <button v-else type="button" class="solid" @click="stop()">{{ words.stop }}</button>
      <button v-if="changed" type="button" class="linkish" @click="reset">{{ words.restart }}</button>
    </div>
    <div class="task-result" role="status">
      <p v-if="state !== 'idle'">{{ packages ? `Getting ${packages}...` : state === 'loading' ? words.getting : words.running }}</p>
      <div v-else-if="problem" class="with-doel"><Doel quiet mood="think" :size="72" /><span><strong>{{ problem }}</strong></span></div>
      <div v-else-if="right" class="with-doel"><Doel quiet mood="cheer" :size="84" /><span><strong>{{ words.yes }}</strong> {{ words.compare }}</span></div>
      <div v-else-if="result" class="with-doel">
        <Doel quiet mood="think" :size="72" />
        <div>
          <p v-if="result.error"><strong>{{ result.error.line ? `Line ${result.error.line} needs a look.` : 'That didn’t run yet.' }}</strong> {{ result.error.hint }}</p>
          <p v-else><strong>{{ words.notYet }}</strong> {{ difference }}</p>
          <p v-if="output.trim() && !result.error">{{ mode === 'sql' ? 'Yours shows:' : words.yours }}</p>
          <pre>{{ result.error ? result.error.text : output }}</pre>
        </div>
      </div>
    </div>
  </div>
</template>
