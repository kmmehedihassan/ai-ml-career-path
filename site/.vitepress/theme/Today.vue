<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { confetti } from './confetti.js'
import { currentWeek, dayKey, dueCount, finishStep, habit, lastSeven, load, nextStep, pickCards, practised, recentDays, save } from './habit.js'
import Doel from './Doel.vue'
import Quiz from './Quiz.vue'
import Tree from './Tree.vue'

const KEY = 'career-path:'
const cards = ref([])
const open = ref('')
const note = ref('')
const poked = ref('')
const info = ref('')

const doneToday = computed(() => ['cards', 'step', 'note'].filter((t) => habit.today[t]).length)
const practisedToday = computed(() => habit.days.includes(dayKey()))
const mood = computed(() => (doneToday.value === 3 ? 'cheer' : practisedToday.value ? 'happy' : new Date().getHours() < 5 ? 'sleep' : 'happy'))
const speech = computed(() => {
  if (poked.value) return poked.value
  if (doneToday.value === 3) return 'All three! Close the laptop and do something nice.'
  if (habit.message) return habit.message
  if (practisedToday.value) return 'Today already counts. Anything more is a bonus.'
  if (!habit.days.length) return 'Hi, I’m Doel! Do one small thing today, and we plant a tree.'
  return 'Good to see you. One small thing is enough for today.'
})
const goalText = computed(() => {
  const left = habit.goal - recentDays.value
  return left <= 0 ? `You practised ${recentDays.value} of the last 7 days. Goal reached.` : `You practised ${recentDays.value} of the last 7 days. Your goal is ${habit.goal}.`
})

function did(task) {
  const before = doneToday.value
  practised(task)
  poked.value = ''
  if (before < 3 && doneToday.value === 3) confetti()
}
function startCards() {
  cards.value = pickCards(3)
  open.value = 'cards'
}
function step() {
  const week = currentWeek.value.n
  finishStep(nextStep.value)
  if (habit.weeks.includes(week)) confetti()
  did('step')
}
function keepNote() {
  const text = note.value.trim()
  if (!text) return
  habit.notes = [{ date: dayKey(), text }, ...habit.notes].slice(0, 400)
  save('notes')
  note.value = ''
  did('note')
}

// A reminder in the person's own calendar. Nothing is sent to us.
const pad = (n) => String(n).padStart(2, '0')
function when() {
  const [h, m] = habit.plan.time.split(':').map(Number)
  const at = new Date()
  at.setHours(h, m, 0, 0)
  if (at < new Date()) at.setDate(at.getDate() + 1)
  const stamp = (d) => `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}T${pad(d.getHours())}${pad(d.getMinutes())}00`
  return [stamp(at), stamp(new Date(at.getTime() + 20 * 6e4))]
}
const LINK = 'https://kmmehedihassan.github.io/ai-ml-career-path/today'
function download(name, type, text) {
  const a = document.createElement('a')
  a.href = URL.createObjectURL(new Blob([text], { type }))
  a.download = name
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href), 1000)
}
function calendarFile() {
  save('plan')
  const [from, to] = when()
  download('practice-reminder.ics', 'text/calendar', ['BEGIN:VCALENDAR', 'VERSION:2.0', 'PRODID:-//AI ML career path//EN', 'BEGIN:VEVENT',
    `UID:practice-${Date.now()}@ai-ml-career-path`, `DTSTAMP:${new Date().toISOString().replace(/[-:]|\.\d+/g, '')}`, `DTSTART:${from}`, `DTEND:${to}`, 'RRULE:FREQ=DAILY',
    'SUMMARY:Ten minutes with Doel', `DESCRIPTION:One small thing is enough. ${LINK}`, `URL:${LINK}`,
    'BEGIN:VALARM', 'ACTION:DISPLAY', 'DESCRIPTION:Ten minutes with Doel', 'TRIGGER:PT0M', 'END:VALARM', 'END:VEVENT', 'END:VCALENDAR'].join('\r\n'))
}
function googleCalendar() {
  save('plan')
  const q = new URLSearchParams({ action: 'TEMPLATE', text: 'Ten minutes with Doel', details: `One small thing is enough. ${LINK}`, dates: when().join('/'), recur: 'RRULE:FREQ=DAILY' })
  window.open(`https://calendar.google.com/calendar/render?${q}`, '_blank', 'noopener')
}

async function tellFriend() {
  const text = `I have practised AI/ML on ${habit.days.length} ${habit.days.length === 1 ? 'day' : 'days'}, and I have a tree to prove it. Practise with me?`
  try {
    if (navigator.share) await navigator.share({ text, url: LINK })
    else { await navigator.clipboard.writeText(`${text} ${LINK}`); info.value = 'Copied. Paste it to a friend.' }
  } catch { /* they closed the share menu */ }
}

// Progress lives in one browser, so let people take it with them.
function backup() {
  const all = Object.fromEntries(Object.keys(localStorage).filter((k) => k.startsWith(KEY)).map((k) => [k, localStorage.getItem(k)]))
  download(`career-path-progress-${dayKey()}.json`, 'application/json', JSON.stringify(all, null, 1))
  info.value = 'Saved. Keep the file somewhere safe.'
}
async function restore(event) {
  const file = event.target.files[0]
  event.target.value = ''
  if (!file) return
  try {
    const entries = Object.entries(JSON.parse(await file.text())).filter(([k, v]) => k.startsWith(KEY) && typeof v === 'string')
    entries.forEach(([, v]) => JSON.parse(v))
    if (!entries.length) throw new Error()
    entries.forEach(([k, v]) => localStorage.setItem(k, v))
    load()
    info.value = 'Your progress is back.'
  } catch {
    info.value = 'That file doesn’t look like a saved copy from this page. Nothing was changed.'
  }
}
const pretty = (key) => new Date(`${key}T12:00`).toLocaleDateString('en', { day: 'numeric', month: 'short' })

onMounted(load)
</script>

<template>
  <div class="home today">
    <header class="today-head">
      <div class="today-hello">
        <Doel :mood="mood" :size="132" @talk="poked = $event" />
        <p class="bubble" aria-live="polite">{{ speech }}</p>
      </div>
      <h1>Today</h1>
      <p class="today-lead">Three small things, about fifteen minutes. <strong>Any one of them counts.</strong></p>
    </header>

    <div class="today-body">
      <ul class="tasks">
        <li :class="{ done: habit.today.cards }">
          <div class="task-top">
            <span class="tick" aria-hidden="true" />
            <div><h2>Three questions</h2><p>{{ dueCount ? `${dueCount} ${dueCount === 1 ? 'card is' : 'cards are'} ready to come back.` : 'New ones that fit your week.' }} About 3 minutes.</p></div>
            <button v-if="open !== 'cards'" type="button" :class="habit.today.cards ? 'quiet' : 'solid'" @click="startCards">{{ habit.today.cards ? 'Three more' : 'Start' }}</button>
          </div>
          <Quiz v-if="open === 'cards'" :cards="cards" @answered="did('')" @finish="did('cards')" @close="open = ''" />
        </li>
        <li :class="{ done: habit.today.step }">
          <div class="task-top">
            <span class="tick" aria-hidden="true" />
            <div>
              <h2>One step from week {{ currentWeek.n }}</h2>
              <p v-if="nextStep" v-html="nextStep.html" />
              <p v-else>Every step of this week is done. <a :href="withBase(currentWeek.link)">Look back at it</a>, or rest.</p>
              <p v-if="nextStep" class="task-note">A long step? Do ten minutes of it today. <a :href="withBase(currentWeek.link)">Open week {{ currentWeek.n }}</a></p>
            </div>
            <div v-if="nextStep" class="task-buttons">
              <button type="button" class="solid" @click="step">Finished it</button>
              <button v-if="!habit.today.step" type="button" class="quiet" @click="did('step')">Did some of it</button>
            </div>
          </div>
        </li>
        <li :class="{ done: habit.today.note }">
          <div class="task-top">
            <span class="tick" aria-hidden="true" />
            <div>
              <h2>One sentence</h2>
              <label for="note">What did you learn, in your own words? Bangla is fine.</label>
            </div>
          </div>
          <form class="note" @submit.prevent="keepNote">
            <input id="note" v-model="note" type="text" maxlength="280" autocomplete="off" placeholder="A loop is like...">
            <button type="submit" class="solid" :disabled="!note.trim()">Keep it</button>
          </form>
        </li>
        <li v-if="practisedToday" class="more">Still fresh? Try <a :href="withBase('/predict')">five puzzles</a> or <a :href="withBase('/mock')">a mock interview</a>.</li>
      </ul>

      <aside>
        <Tree :days="habit.days.length" :weeks="habit.weeks.length" :solved="habit.solved" />
        <ol class="seven" aria-label="The last seven days">
          <li v-for="d in lastSeven" :key="d.key" :class="{ done: d.done, now: d.today }"><span>{{ d.name }}</span><i :aria-label="d.done ? 'practised' : 'rest'" /></li>
        </ol>
        <p>{{ goalText }} <template v-if="habit.goal > recentDays">Rest days are allowed.</template></p>
        <label class="goal">Days a week I want to practise
          <select v-model.number="habit.goal" @change="save('goal')"><option v-for="n in [2, 3, 4, 5, 6]" :key="n">{{ n }}</option></select>
        </label>
      </aside>
    </div>

    <section class="cue" aria-labelledby="cue-title">
      <h2 id="cue-title">Choose your moment</h2>
      <p>“I’ll study more” rarely works. “After dinner, I sit at my desk and open this page” often does.</p>
      <form class="cue-form" @submit.prevent>
        <label>After I <input v-model="habit.plan.after" type="text" maxlength="60" placeholder="finish dinner" @change="save('plan')"></label>
        <label>at about <input v-model="habit.plan.time" type="time" required @change="save('plan')"></label>
        <span>I open this page and do one small thing.</span>
      </form>
      <div class="demo-buttons">
        <button type="button" class="solid" @click="googleCalendar">Add to Google Calendar</button>
        <button type="button" class="quiet" @click="calendarFile">Download for another calendar</button>
      </div>
    </section>

    <section v-if="habit.notes.length" aria-labelledby="notes-title">
      <h2 id="notes-title">What you have learned</h2>
      <ul class="notes"><li v-for="(n, i) in habit.notes.slice(0, 12)" :key="i"><time :datetime="n.date">{{ pretty(n.date) }}</time> {{ n.text }}</li></ul>
    </section>

    <section aria-labelledby="keep-title">
      <h2 id="keep-title">Keep your tree safe</h2>
      <p>Everything here stays in this browser. Save a copy before you change phones or clear your history. Little internet? <a :href="withBase('/offline')">Use the site offline</a>.</p>
      <div class="demo-buttons">
        <button type="button" class="quiet" @click="backup">Save a copy</button>
        <label class="quiet file">Load a copy<input type="file" accept="application/json,.json" @change="restore"></label>
        <button type="button" class="quiet" @click="tellFriend">Invite a friend</button>
      </div>
      <p aria-live="polite">{{ info }}</p>
      <p><a :href="withBase('/roadmap/study-habits#why-the-today-page-works')">Why this page works the way it does</a></p>
    </section>
  </div>
</template>
