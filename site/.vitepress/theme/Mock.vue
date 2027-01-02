<script setup>
// A mock interview for one: a question, a clock, your own voice, then an honest look.
import { computed, nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { confetti } from './confetti.js'
import { grade, practised } from './habit.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'

const SIZES = [[3, 'Short, 10 minutes'], [5, 'Normal, 20 minutes'], [8, 'Long, 30 minutes']]
const TOPICS = { ai: ['LLMs, RAG and agents', 'MLOps', 'ML basics', 'Python and SQL'], ml: ['ML basics', 'Statistics', 'Deep learning', 'MLOps', 'Python and SQL'] }
const CHECKS = ['The answer was in my first two sentences', 'I gave an example or a number', 'I said what could go wrong, or what I would check']
const INTRO = { text: 'Tell me about yourself.', q: 'Tell me about yourself.', seconds: 90, topic: 'Introduction',
  a: `<p>Present, then past, then why here, in under 90 seconds. End with this job. <a href="${withBase('/interview/07-behavioural#your-one-minute-introduction')}">See an example</a>.</p>` }

const ready = ref(false)        // a choice made before the page is awake would be lost, so wait
const role = ref('ai')
const size = ref(5)
const aloud = ref(true)
const record = ref(false)
const stage = ref('setup')        // setup, think, answer, look, end
const list = ref([])
const at = ref(0)
const left = ref(0)
const ticks = ref([])
const results = ref([])
const history = ref([])
const voice = ref('')             // the recording of this answer
const trouble = ref('')
const heading = ref(null)
let clock, ends, stream, recorder, chunks

const question = computed(() => list.value[at.value])
const good = computed(() => results.value.filter((r) => r.good).length)
const weak = computed(() => results.value.filter((r) => !r.good))
const time = computed(() => `${left.value < 0 ? '+' : ''}${Math.floor(Math.abs(left.value) / 60)}:${String(Math.abs(left.value) % 60).padStart(2, '0')}`)

function shuffle(items) {
  const a = [...items]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}
function choose() {
  const from = (names) => data.topics.filter((t) => names.includes(t.name)).flatMap((t) => t.cards.map((c) => ({ ...c, topic: t.name, seconds: 120 })))
  const pool = from(TOPICS[role.value])
  const core = data.roles[role.value].questions
  const about = size.value === 8 ? 2 : 1
  const stories = size.value === 8 ? 1 : 0
  const need = size.value - 1 - about - stories
  // Half from the questions that matter most for this job, the rest from anywhere.
  const first = shuffle(pool.filter((c) => core.includes(c.text))).slice(0, Math.ceil(need / 2))
  const rest = shuffle(pool.filter((c) => !first.includes(c))).slice(0, need - first.length)
  return [INTRO, ...shuffle([...first, ...rest]), ...shuffle(from(['Scenarios'])).slice(0, stories),
    ...shuffle(data.behaviour).slice(0, about).map((b) => ({ ...b, topic: 'About you', seconds: 120 }))]
}

function speak() {
  if (!aloud.value || !window.speechSynthesis) return
  speechSynthesis.cancel()
  const words = new SpeechSynthesisUtterance(question.value.text.replace(/[`*]/g, ''))
  words.lang = 'en-US'
  words.rate = 0.95
  speechSynthesis.speak(words)
}
async function begin() {
  trouble.value = ''
  if (record.value) {
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    } catch {
      record.value = false
      trouble.value = 'The microphone is blocked or missing, so this interview runs without recording.'
    }
  }
  list.value = choose()
  results.value = []
  at.value = 0
  ask()
}
function ask() {
  stage.value = 'think'
  ticks.value = []
  if (voice.value) URL.revokeObjectURL(voice.value)
  voice.value = ''
  speak()
  nextTick(() => heading.value?.focus())
}
function answer() {
  window.speechSynthesis?.cancel()
  stage.value = 'answer'
  ends = Date.now() + question.value.seconds * 1000
  left.value = question.value.seconds
  clock = setInterval(() => { left.value = Math.round((ends - Date.now()) / 1000) }, 250)
  if (stream) {
    chunks = []
    recorder = new MediaRecorder(stream)
    recorder.ondataavailable = (e) => chunks.push(e.data)
    recorder.onstop = (e) => { if (stage.value === 'look') voice.value = URL.createObjectURL(new Blob(chunks, { type: e.target.mimeType })) }
    recorder.start()
  }
}
function finish() {
  clearInterval(clock)
  stage.value = 'look'
  if (recorder?.state === 'recording') recorder.stop()
  practised('')
  nextTick(() => heading.value?.focus())
}
function mark(isGood) {
  const q = question.value
  results.value.push({ ...q, good: isGood, ticks: ticks.value.length, late: left.value < 0 })
  if (data.topics.some((t) => t.cards.some((c) => c.q === q.q))) grade(q.q, isGood)
  if (at.value + 1 < list.value.length) { at.value++; ask(); return }
  stage.value = 'end'
  history.value = [{ at: Date.now(), role: role.value, good: good.value, of: list.value.length }, ...history.value].slice(0, 30)
  write('mock:history', history.value)
  release()
  confetti()
  nextTick(() => heading.value?.focus())
}
function release() {
  clearInterval(clock)
  window.speechSynthesis?.cancel()
  if (recorder?.state === 'recording') recorder.stop()
  stream?.getTracks().forEach((t) => t.stop())
  stream = recorder = null
  if (voice.value) URL.revokeObjectURL(voice.value)
  voice.value = ''
}
function leave() {
  stage.value = 'setup'
  release()
}
const day = (ms) => new Date(ms).toLocaleDateString('en', { day: 'numeric', month: 'short' })

onMounted(() => {
  history.value = read('mock:history', [])
  role.value = read('prep', null)?.role || 'ai'
  ready.value = true
})
onBeforeUnmount(release)
</script>

<template>
  <div class="mock">
    <form v-if="stage === 'setup'" class="finder mock-setup" @submit.prevent="begin">
      <fieldset :disabled="!ready">
        <legend>Which job?</legend>
        <label v-for="(r, id) in data.roles" :key="id"><input v-model="role" type="radio" name="mock-role" :value="id"><span>{{ r.name }}</span></label>
      </fieldset>
      <fieldset :disabled="!ready">
        <legend>How long?</legend>
        <label v-for="[n, name] in SIZES" :key="n"><input v-model.number="size" type="radio" name="mock-size" :value="n"><span>{{ name }}</span></label>
      </fieldset>
      <div class="mock-options">
        <label><input v-model="aloud" type="checkbox" :disabled="!ready"> Read the questions aloud</label>
        <label><input v-model="record" type="checkbox" :disabled="!ready"> Record my answers, so I can listen back</label>
        <p>Recordings stay on your device, and each one is deleted when you move to the next question.</p>
        <button type="submit" class="solid" :disabled="!ready">Start the interview</button>
      </div>
    </form>

    <div v-else-if="stage !== 'end'" class="quiz-card">
      <div class="mock-top">
        <p class="quiz-count">Question {{ at + 1 }} of {{ list.length }}, {{ question.topic }}</p>
        <button type="button" class="linkish" @click="leave">Leave</button>
      </div>
      <p v-if="trouble" class="sandbox-small" role="status">{{ trouble }}</p>
      <div class="today-hello">
        <Doel quiet tie :mood="stage === 'look' ? 'happy' : 'think'" :size="118" />
        <div ref="heading" tabindex="-1" class="bubble mock-question" v-html="question.q" />
      </div>

      <template v-if="stage === 'think'">
        <p>Take a few seconds. Then start with the answer itself, and explain after.</p>
        <div class="demo-buttons">
          <button type="button" class="solid" @click="answer">Start talking</button>
          <button v-if="aloud" type="button" class="quiet" @click="speak">Say it again</button>
        </div>
      </template>

      <template v-else-if="stage === 'answer'">
        <div class="mock-clock" :class="{ late: left < 0 }">
          <strong role="timer">{{ time }}</strong>
          <span class="mock-bar"><i :style="{ width: `${Math.max(0, left / question.seconds) * 100}%` }" /></span>
          <span>{{ left < 0 ? 'Time to close your answer.' : stream ? 'Recording. Talk out loud.' : 'Talk out loud, as if somebody listens.' }}</span>
        </div>
        <button type="button" class="solid" @click="finish">I’m finished</button>
      </template>

      <template v-else>
        <div v-if="voice" class="mock-voice"><p>Listen to yourself. Everybody hates this, and it works.</p><audio controls :src="voice" /></div>
        <h3>A good answer</h3>
        <div class="quiz-answer" v-html="question.a" />
        <fieldset class="mock-checks">
          <legend>What did you do?</legend>
          <label v-for="c in CHECKS" :key="c"><input v-model="ticks" type="checkbox" :value="c"> {{ c }}</label>
        </fieldset>
        <div class="demo-buttons">
          <button type="button" class="solid" @click="mark(true)">Good enough for a real one</button>
          <button type="button" class="quiet" @click="mark(false)">Needs more practice</button>
        </div>
      </template>
    </div>

    <div v-else class="quiz-card">
      <Doel quiet tie mood="cheer" :size="118" />
      <div ref="heading" tabindex="-1" class="quiz-question">You did a whole interview. {{ good }} of {{ results.length }} answers were good enough.</div>
      <p v-if="results.some((r) => r.late)">{{ results.filter((r) => r.late).length }} went over time. Shorter answers leave room for the questions you want to get.</p>
      <p v-if="results.filter((r) => r.ticks < 2).length > results.length / 2">Work on the shape of your answers: first the answer, then an example, then what could go wrong.</p>
      <template v-if="weak.length">
        <h3>Practise these</h3>
        <details v-for="r in weak" :key="r.q"><summary v-html="r.q" /><div v-html="r.a" /></details>
        <p>The technical ones also come back on your <a :href="withBase('/today')">Today page</a>.</p>
      </template>
      <div class="demo-buttons">
        <button type="button" class="solid" @click="leave">Another interview</button>
      </div>
      <p>Next, ask a friend to play the interviewer. The <a :href="withBase('/interview/11-mock-interviews')">mock interview kit</a> has scripts for them.</p>
    </div>

    <template v-if="stage === 'setup' && history.length">
      <h2 id="before">Your interviews so far</h2>
      <ul class="notes"><li v-for="h in history.slice(0, 10)" :key="h.at"><time>{{ day(h.at) }}</time> {{ data.roles[h.role].name }}, {{ h.good }} of {{ h.of }} good enough</li></ul>
    </template>
  </div>
</template>
