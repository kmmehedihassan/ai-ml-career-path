<script setup>
// A small timer on every page. While it runs, menus disappear.
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useRoute } from 'vitepress'
import { confetti } from './confetti.js'
import { practised } from './habit.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'

const route = useRoute()
const ready = ref(false)
const state = ref('closed')      // closed, choose, running, finished
const minutes = ref(10)
const task = ref('')
const ends = ref(0)
const now = ref(0)
const back = ref('')
let ticker, left, hide

const clock = computed(() => {
  const s = Math.max(0, Math.ceil((ends.value - now.value) / 1000))
  return `${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}`
})
const hidden = computed(() => /\/(today|ai-ml-career-path\/)$/.test(route.path) && state.value === 'closed')

function tick() {
  now.value = Date.now()
  if (state.value === 'running' && now.value >= ends.value) finish()
}
function begin() {
  ends.value = Date.now() + minutes.value * 6e4
  state.value = 'running'
  write('focus', { ends: ends.value, task: task.value, minutes: minutes.value })
  tick()
}
function finish() {
  state.value = 'finished'
  write('focus', null)
  practised('')
  confetti()
}
function stop() {
  state.value = 'closed'
  back.value = ''
  write('focus', null)
}
function away() {
  if (state.value !== 'running') return
  if (document.hidden) { left = Date.now(); return }
  const gone = Math.round((Date.now() - left) / 6e4)
  tick()
  if (gone < 1 || state.value !== 'running') return
  back.value = `You were away for ${gone} ${gone === 1 ? 'minute' : 'minutes'}. If that was the lesson, great. If not, no problem${task.value ? `: ${task.value}` : ', start here again'}.`
  clearTimeout(hide)
  hide = setTimeout(() => { back.value = '' }, 9000)
}

watch(state, (s) => document.documentElement.classList.toggle('focus-on', s === 'running'))
onMounted(() => {
  ready.value = true
  const saved = read('focus', null)
  if (saved && saved.ends > Date.now()) {
    Object.assign(ends, { value: saved.ends }); task.value = saved.task; minutes.value = saved.minutes; state.value = 'running'
  } else if (saved) write('focus', null)
  ticker = setInterval(tick, 500)
  tick()
  document.addEventListener('visibilitychange', away)
  window.addEventListener('open-focus', () => { if (state.value !== 'running') state.value = 'choose' })
})
onBeforeUnmount(() => { clearInterval(ticker); document.removeEventListener('visibilitychange', away) })
</script>

<template>
  <div v-if="ready && !hidden" class="focus" :class="state">
    <button v-if="state === 'closed'" type="button" class="focus-open" @click="state = 'choose'">
      <Doel quiet :size="40" /><span>Focus</span>
    </button>

    <form v-else-if="state === 'choose'" class="focus-box" aria-label="Focus timer" @submit.prevent="begin">
      <p><strong>One thing at a time.</strong> The menus hide until the timer ends.</p>
      <label>I will work on <input v-model="task" type="text" maxlength="60" placeholder="exercise 1"></label>
      <div class="finder-row" role="radiogroup" aria-label="Minutes">
        <label v-for="m in [5, 10, 25]" :key="m"><input v-model.number="minutes" type="radio" name="minutes" :value="m"><span>{{ m }} min</span></label>
      </div>
      <div class="demo-buttons"><button type="submit" class="solid">Start</button><button type="button" class="quiet" @click="state = 'closed'">Not now</button></div>
    </form>

    <div v-else-if="state === 'running'" class="focus-bar">
      <Doel quiet :mood="back ? 'think' : 'happy'" :size="40" />
      <span class="focus-task" aria-live="polite">{{ back || task || 'Just this page. Nothing else.' }}</span>
      <span class="focus-clock" role="timer">{{ clock }}</span>
      <button type="button" class="quiet" @click="stop">Stop</button>
    </div>

    <div v-else class="focus-box" role="status">
      <Doel quiet mood="cheer" :size="84" />
      <p><strong>{{ minutes }} minutes, done.</strong> Stand up, drink some water and look at something far away.</p>
      <div class="demo-buttons"><button type="button" class="solid" @click="state = 'closed'">Take a break</button><button type="button" class="quiet" @click="begin">Another {{ minutes }}</button></div>
    </div>
  </div>
</template>
