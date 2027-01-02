<script setup>
// Guess what a small program prints, then watch it run.
import { computed, nextTick, onMounted, ref } from 'vue'
import { data } from './puzzles.data.js'
import { confetti } from './confetti.js'
import { practised } from './habit.js'
import { request } from './sandbox.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'

const ROUND = 5
const ready = ref(false)        // a choice made before the page is awake would be lost, so wait
const level = ref('easy')
const solved = ref({})        // id -> true or false, for the last guess
const round = ref([])
const at = ref(0)
const picked = ref(null)
const right = ref(0)
const top = ref(null)

const puzzle = computed(() => round.value[at.value])
const finished = computed(() => round.value.length > 0 && !puzzle.value)
const count = (id) => data.puzzles.filter((p) => p.level === id && solved.value[p.id]).length
const size = (id) => data.puzzles.filter((p) => p.level === id).length
const say = (o) => ({ error: 'It stops with an error', nothing: 'It prints nothing' })[o] || o

function shuffle(list) {
  const a = [...list]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}
// New ones first, then the ones that went wrong, then the rest.
function start() {
  const rank = (p) => (solved.value[p.id] === undefined ? 0 : solved.value[p.id] ? 2 : 1)
  round.value = shuffle(data.puzzles.filter((p) => p.level === level.value)).sort((a, b) => rank(a) - rank(b)).slice(0, ROUND)
    .map((p) => ({ ...p, answer: p.options[0], options: shuffle(p.options) }))
  at.value = 0
  right.value = 0
  picked.value = null
}
function guess(option) {
  if (picked.value) return
  picked.value = option
  const good = option === puzzle.value.answer
  if (good) right.value++
  solved.value = { ...solved.value, [puzzle.value.id]: good }
  write('puzzles', solved.value)
  practised('')
}
async function next() {
  at.value++
  picked.value = null
  if (finished.value && right.value === round.value.length) confetti()
  await nextTick()
  top.value?.focus()
}
function watchIt() {
  const { mode, code } = puzzle.value
  request.value = { mode, code: `${code}\n`, note: mode === 'sql' ? '' : 'Press Next and watch the variables.', start: mode === 'sql' ? 'run' : 'slowly' }
}

onMounted(() => {
  ready.value = true
  solved.value = read('puzzles', {})
  level.value = data.levels.find(([id]) => count(id) < size(id))?.[0] || 'tricky'
  start()
})
</script>

<template>
  <div class="predict">
    <div class="finder predict-levels">
      <div class="finder-row" role="radiogroup" aria-label="Level">
        <label v-for="[id, name] in data.levels" :key="id"><input v-model="level" type="radio" name="level" :disabled="!ready" :value="id" @change="start"><span>{{ name }} {{ count(id) }}/{{ size(id) }}</span></label>
      </div>
    </div>

    <div v-if="puzzle" class="quiz-card">
      <p ref="top" tabindex="-1" class="quiz-count">Puzzle {{ at + 1 }} of {{ round.length }}</p>
      <div class="vp-doc" v-html="puzzle.html" />
      <p class="predict-ask">{{ puzzle.mode === 'sql' ? 'What does it show?' : 'What does it print?' }}</p>
      <div class="predict-options">
        <button
          v-for="o in puzzle.options" :key="o" type="button" :disabled="!!picked"
          :class="{ right: picked && o === puzzle.answer, wrong: picked === o && o !== puzzle.answer, words: say(o) !== o }" @click="guess(o)"
        ><span>{{ say(o) }}</span><em v-if="picked && o === puzzle.answer">{{ picked === o ? 'Yes!' : 'This one' }}</em><em v-else-if="picked === o">Your guess</em></button>
      </div>
      <div v-if="picked" class="with-doel predict-why" role="status">
        <Doel quiet :mood="picked === puzzle.answer ? 'cheer' : 'think'" :size="84" />
        <div>
          <p v-html="puzzle.why" />
          <div class="demo-buttons">
            <button type="button" class="solid" @click="next">{{ at + 1 === round.length ? 'See my score' : 'Next puzzle' }}</button>
            <button type="button" class="quiet" @click="watchIt">{{ puzzle.mode === 'sql' ? 'Run it and change it' : 'Watch it run, line by line' }}</button>
          </div>
        </div>
      </div>
    </div>

    <div v-else-if="finished" class="quiz-card">
      <Doel quiet :mood="right === round.length ? 'cheer' : 'happy'" :size="104" />
      <div ref="top" tabindex="-1" class="quiz-question">{{ right }} of {{ round.length }} right.</div>
      <p>{{ right === round.length ? 'You can run Python in your head. Interviewers love that.' : 'A wrong guess is the useful kind: now you know where your picture of Python was different. Those puzzles come back in a later round.' }}</p>
      <button type="button" class="solid" @click="start">Five more</button>
    </div>
  </div>
</template>
