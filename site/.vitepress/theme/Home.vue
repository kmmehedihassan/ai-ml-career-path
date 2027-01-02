<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { currentWeek, habit, hasStep, load, markStep, nextStep } from './habit.js'
import Doel from './Doel.vue'
import Finder from './Finder.vue'
import KindIcon from './KindIcon.vue'
import PathMap from './PathMap.vue'
import StepCard from './StepCard.vue'

const poked = ref('')
const started = computed(() => habit.ready && (habit.days.length > 0 || habit.weeks.length > 0))
const week = computed(() => currentWeek.value)
const step = computed(() => nextStep.value || week.value.steps[0])
const at = computed(() => week.value.steps.indexOf(step.value) + 1)
const count = computed(() => week.value.steps.filter((s) => hasStep(week.value, s)).length)
const speech = computed(() => poked.value || (started.value ? 'Welcome back! I kept your place.' : 'Hi, I’m Doel. You do the steps, and I come along.'))

const KINDS = [
  ['Learn', 'Read a short lesson, and run every example in the page.'],
  ['Practise', 'Small tasks that tell you at once whether you are right.'],
  ['Build', 'Make the thing yourself. Most of your time goes here.'],
  ['Explain', 'Say it in your own words. Where you stop is what to review.'],
]
const SHELVES = [
  ['Learn', [['Basics, from zero', '/basics/', 'Python, Git, SQL, pandas, PyTorch, web'], ['Lessons', '/lessons/', 'The big ideas, worked out by hand'], ['Theory', '/theory/', 'The same ideas as everyday pictures'], ['Watch how AI works', '/watch', 'Ten short animations'], ['Free videos and courses', '/roadmap/resources', 'Extra, if you like a second teacher']]],
  ['Practise', [['Today', '/today', 'Three small things, and a mango tree'], ['Sandbox', '/sandbox', 'Write and run any Python or SQL'], ['Guess the output', '/predict', '34 puzzles, then watch the code run'], ['Coding exercises', '/exercises/', '20 exercises with tests'], ['Ideas you can move', '/play', 'Seven demos with sliders'], ['Quiz', '/quiz', 'All questions, by topic']]],
  ['Get the job', [['What the market asks for', '/career/market', '332 open AI engineer jobs, counted'], ['Make your CV stronger', '/cv', 'Your next three works, and better words'], ['Short job prep', '/prep', 'A plan for 3, 7 or 14 days'], ['Mock interview', '/mock', 'Answer out loud, against the clock'], ['Interview questions', '/interview/', '130 questions with answers'], ['Getting hired', '/career/getting-hired', 'CV, portfolio and applications'], ['Use it offline', '/offline', 'Everything on your phone, without internet']]],
]

const wide = ref(true)        // on a phone, the long lists start closed
onMounted(() => { load(); wide.value = innerWidth > 860 })
</script>

<template>
  <div class="home">
    <header class="hero">
      <div class="hero-words">
        <h1>From your first line of Python to your first AI job</h1>
        <p>36 weeks, one clear step at a time. Every lesson is here, the code runs in the page, and it’s free. You don’t need another course.</p>
        <p class="hero-bn" lang="bn">বাংলায় পড়তে চান? <a :href="withBase('/bangla')">বাংলায় শুরু করুন</a></p>
        <div class="today-hello">
          <Doel :size="128" @talk="poked = $event" />
          <p class="bubble" aria-live="polite">{{ speech }}</p>
        </div>
      </div>
      <section class="next-step" aria-labelledby="next-title">
        <h2 id="next-title">{{ started ? 'Your next step' : 'Your first step' }}</h2>
        <p class="next-where"><a :href="withBase(week.link)">Week {{ week.n }}: {{ week.title }}</a>, step {{ at }} of {{ week.steps.length }}</p>
        <StepCard :step="step" :first="!started" @tick="markStep(week, step)" />
        <p class="next-other"><template v-if="started && count">{{ count }} of {{ week.steps.length }} steps done this week. </template>Not your level? <a href="#find">Find your week</a></p>
      </section>
    </header>

    <section id="path" class="path" aria-labelledby="path-title">
      <div class="path-head">
        <h2 id="path-title">The whole way, in 36 weeks</h2>
        <p>{{ habit.weeks.length ? `${habit.weeks.length} of 36 weeks walked. ` : '' }}You leave the village at dawn, and reach the city at night. Choose any stone to open that week.</p>
      </div>
      <PathMap />
    </section>

    <section class="kinds" aria-labelledby="kinds-title">
      <h2 id="kinds-title">Every week works the same way</h2>
      <ol>
        <li v-for="[kind, text] in KINDS" :key="kind"><KindIcon :kind="kind" :size="56" /><h3>{{ kind }}</h3><p>{{ text }}</p></li>
      </ol>
      <p>Each step tells you <strong>what</strong> to do, <strong>how</strong> to do it, and <strong>when it’s done</strong>. About ten hours a week. Slower is fine. <a :href="withBase('/start')">Read how it works</a></p>
    </section>

    <section id="find" class="find" aria-labelledby="find-title">
      <div>
        <h2 id="find-title">Not a beginner? Find your week</h2>
        <p>Three questions, and the path above starts in the right place. If you aren’t sure, start one step earlier. An easy week builds confidence.</p>
        <p>Already write code for a living? There is a <a :href="withBase('/roadmap/fast-track')">12-week fast track</a>.</p>
      </div>
      <Finder />
    </section>

    <section class="shelves" aria-labelledby="shelves-title">
      <h2 id="shelves-title">Look something up</h2>
      <div>
        <section v-for="[name, items] in SHELVES" :key="name">
          <details :open="wide">
            <summary><h3>{{ name }}</h3></summary>
            <ul><li v-for="[title, link, text] in items" :key="link"><a :href="withBase(link)">{{ title }}</a><span>{{ text }}</span></li></ul>
          </details>
        </section>
      </div>
    </section>
  </div>
</template>
