<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { read, write } from './store.js'
import { currentWeek, habit, load, practised } from './habit.js'
import Doel from './Doel.vue'
import Finder from './Finder.vue'
import Gallery from './Gallery.vue'
import Journey from './Journey.vue'
import Play from './Play.vue'

const all = data.phases.flatMap((p) => p.weeks)
const open = ref(1)
const done = ref([])         // weeks
const checked = ref({})      // page -> finished steps, shared with the phase pages

const week = computed(() => all[open.value - 1])
const isDone = computed(() => done.value.includes(open.value))
const has = (w, step) => (checked.value[w.page] || []).includes(step.key)
const left = computed(() => week.value.steps.filter((s) => !has(week.value, s)).length)

function saveWeeks(list) {
  done.value = list
  write('weeks', list)
}
function tickWeek() {
  saveWeeks(isDone.value ? done.value.filter((n) => n !== open.value) : [...done.value, open.value])
}
function tickStep(step) {
  const page = week.value.page
  const list = checked.value[page] || []
  checked.value = { ...checked.value, [page]: has(week.value, step) ? list.filter((k) => k !== step.key) : [...list, step.key] }
  write(`checks:${page}`, checked.value[page])
  if (has(week.value, step)) practised('step')
  if (!left.value && !isDone.value) tickWeek()
}

const poked = ref('')
const speech = computed(() => poked.value || (habit.days.length
  ? 'Welcome back! Three small things today?'
  : 'Hi, I’m Doel. Answer three questions, and I’ll find your first step.'))

onMounted(() => {
  checked.value = Object.fromEntries(data.phases.map((p) => [p.weeks[0].page, read(`checks:${p.weeks[0].page}`, [])]))
  const finished = all.filter((w) => w.steps.every((s) => has(w, s))).map((w) => w.n)
  done.value = [...new Set([...read('weeks', []), ...finished])]
  load()
  open.value = currentWeek.value.n
})

const shelves = [
  ['Today', '/today', 'Three small things a day, a mango tree that grows, and a bird with opinions.'],
  ['Sandbox', '/sandbox', 'Write and run any Python or SQL. Nothing to install, and it works on a phone.'],
  ['Guess the output', '/predict', '34 small puzzles. Guess what the code prints, then watch it run line by line.'],
  ['Lessons', '/lessons/', '15 ideas worked out by hand, with numbers small enough to check on paper.'],
  ['Theory', '/theory/', '18 topics in plain words, each with an everyday picture and a curve.'],
  ['Coding exercises', '/exercises/', '20 exercises you write and test right here in the browser, from easy to hard.'],
  ['Examples', '/examples/', 'Four small projects to read and run, mistakes and trade-offs included.'],
  ['Short job prep', '/prep', 'Interview soon? Find your weakest topics and get a plan for 3, 7 or 14 days.'],
  ['Mock interview', '/mock', 'Hear a question, answer out loud against the clock, then listen to yourself.'],
  ['Interview questions', '/interview/', '124 questions with answers, five system designs and a mock interview kit.'],
  ['Getting hired', '/career/getting-hired', 'CV, portfolio, finding openings, and what to do when nobody replies.'],
  ['Offline', '/offline', 'Save the whole site on your phone, with Python, and learn without internet.'],
]
</script>

<template>
  <div class="home">
    <header class="intro">
      <div>
        <h1>From your first Python script to your first AI job</h1>
        <p>A free 36-week plan for beginners, in simple English, with a page in <a :href="withBase('/bangla')">বাংলা</a>. Every week has small steps, so you always know what to do next.</p>
        <p>New here? <a :href="withBase('/start')">Read how it works</a> in ten minutes, or <a :href="withBase('/sandbox')">write your first program now</a>. Nothing to install.</p>
        <div class="today-hello">
          <Doel :size="118" @talk="poked = $event" />
          <div><p class="bubble" aria-live="polite">{{ speech }}</p><a v-if="habit.days.length" class="solid" :href="withBase('/today')">Open today’s practice</a></div>
        </div>
      </div>
      <Finder />
    </header>

    <section class="plan" aria-labelledby="plan-title">
      <h2 id="plan-title">Your 36 weeks</h2>
      <p class="plan-lead">{{ done.length ? `${done.length} of 36 weeks done. Saved in this browser.` : 'Choose a week to see its steps. Tick them off as you go.' }}</p>
      <div class="plan-body">
        <div class="plan-map">
          <Journey v-model="open" />
          <div class="sheet">
            <div v-for="phase in data.phases" :key="phase.name" class="sheet-row" role="group" :aria-label="phase.name">
              <span class="sheet-name">{{ phase.name }}</span>
              <span class="boxes">
                <button
                  v-for="w in phase.weeks" :key="w.n" type="button"
                  :class="['box', { done: done.includes(w.n), open: w.n === open }]"
                  :aria-pressed="w.n === open"
                  :aria-label="`Week ${w.n}, ${w.title}${done.includes(w.n) ? ', done' : ''}`"
                  @click="open = w.n"
                >{{ w.n }}</button>
              </span>
            </div>
          </div>
        </div>
        <div class="week">
          <h3>Week {{ week.n }}: {{ week.title }}</h3>
          <p v-html="week.idea" />
          <ul>
            <li v-for="step in week.steps" :key="step.key">
              <label><input type="checkbox" :checked="has(week, step)" @change="tickStep(step)"><span v-html="step.html" /></label>
            </li>
          </ul>
          <p class="week-done"><strong>Move on when:</strong> <span v-html="week.done" /></p>
          <div class="week-actions">
            <button type="button" :class="isDone ? 'quiet' : 'solid'" @click="tickWeek">{{ isDone ? 'Not done after all' : `Week ${week.n} is done` }}</button>
            <a :href="withBase(week.link)">Open the full page</a>
          </div>
        </div>
      </div>
    </section>

    <section class="method" aria-labelledby="method-title">
      <h2 id="method-title">How to study, every week</h2>
      <ol>
        <li><strong>Learn</strong><span class="method-bar" style="--h: 4" /><span>4 hours. Read or watch one thing, with a pencil.</span></li>
        <li><strong>Build</strong><span class="method-bar" style="--h: 5" /><span>5 hours. Close it, and make the thing yourself.</span></li>
        <li><strong>Explain</strong><span class="method-bar" style="--h: 1" /><span>1 hour. Write five lines to a friend. Where you get stuck is what to review.</span></li>
      </ol>
    </section>

    <section class="try" aria-labelledby="try-title">
      <h2 id="try-title">See an idea move</h2>
      <p>Drag the slider to the right. The model gets better at what it studied. What happens on new points?</p>
      <Play name="overfitting" />
      <p><a :href="withBase('/play')">Play with six more ideas</a></p>
    </section>

    <section aria-labelledby="lessons-title">
      <h2 id="lessons-title">The fifteen lessons</h2>
      <Gallery folder="lessons" />
    </section>

    <section class="shelves" aria-labelledby="shelves-title">
      <h2 id="shelves-title">Everything inside</h2>
      <dl>
        <div v-for="[name, link, text] in shelves" :key="link">
          <dt><a :href="withBase(link)">{{ name }}</a></dt>
          <dd>{{ text }}</dd>
        </div>
      </dl>
    </section>
  </div>
</template>
