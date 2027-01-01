<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { read, write } from './store.js'

const all = data.phases.flatMap((p) => p.weeks.map((w) => ({ ...w, phase: p.name })))
const done = ref([])
const open = ref(1)

const week = computed(() => all.find((w) => open.value >= w.from && open.value <= w.to))
const label = computed(() => (week.value.from === week.value.to ? `Week ${week.value.from}` : `Weeks ${week.value.from} to ${week.value.to}`))
const isDone = computed(() => done.value.includes(open.value))
const numbers = (phase) => phase.weeks.flatMap((w) => Array.from({ length: w.to - w.from + 1 }, (_, i) => w.from + i))

function toggle() {
  done.value = isDone.value ? done.value.filter((n) => n !== open.value) : [...done.value, open.value]
  write('weeks', done.value)
}

onMounted(() => {
  done.value = read('weeks', [])
  // Open the first week that isn't finished.
  const next = Array.from({ length: 36 }, (_, i) => i + 1).find((n) => !done.value.includes(n))
  open.value = next || 36
})

const starts = [
  ['I have never written code', 'Your first seven days', '/roadmap/first-week'],
  ['I know Python but not ML', 'The roadmap from week 7', '/roadmap/#phase-1-foundations-weeks-18'],
  ['I already work as a developer', 'The 12-week fast track', '/roadmap/fast-track'],
  ['I don’t know which job I want', 'Which role fits you', '/career/roles'],
  ['I have an interview soon', 'The interview plan', '/interview/'],
]
const shelves = [
  ['Lessons', '/lessons/', '12 ideas worked out by hand, with numbers small enough to check on paper.'],
  ['Theory', '/theory/', '18 topics in plain words. Each starts with an everyday picture.'],
  ['Coding exercises', '/exercises/', '20 exercises with tests that mark your work, from text tools to an agent loop.'],
  ['Examples', '/examples/', 'Three small projects to read and run, mistakes and trade-offs included.'],
  ['Interview questions', '/interview/', '119 questions with answers, five system designs and a mock interview kit.'],
  ['Getting hired', '/career/getting-hired', 'CV, portfolio, finding openings, and what to do when nobody replies.'],
]
</script>

<template>
  <div class="home">
    <header class="intro">
      <h1>From your first Python script to your first AI job</h1>
      <p>A free 36-week plan for beginners, in simple English, with a page in <a :href="withBase('/bangla')">বাংলা</a>. About 10 hours a week. No GPU, no paid course, no sign-up.</p>
      <div class="intro-actions">
        <a class="solid" :href="withBase('/roadmap/first-week')">Start with day 1</a>
        <a class="quiet" :href="withBase('/quiz')">Test what you know</a>
      </div>
    </header>

    <section class="plan" aria-labelledby="plan-title">
      <div class="plan-head">
        <h2 id="plan-title">The plan, week by week</h2>
        <p>{{ done.length ? `${done.length} of 36 weeks done. Saved in this browser.` : 'Choose a week to see what it holds. Tick it off when you finish.' }}</p>
      </div>
      <div class="plan-body">
        <div class="sheet">
          <div v-for="phase in data.phases" :key="phase.name" class="sheet-row" role="group" :aria-label="phase.name">
            <span class="sheet-name">{{ phase.name }}</span>
            <span class="boxes">
              <button
                v-for="n in numbers(phase)" :key="n" type="button"
                :class="['box', { done: done.includes(n), open: n === open }]"
                :aria-pressed="n === open"
                :aria-label="`Week ${n}${done.includes(n) ? ', done' : ''}`"
                @click="open = n"
              >{{ n }}</button>
            </span>
          </div>
        </div>
        <div class="week" aria-live="polite">
          <h3>{{ label }}</h3>
          <dl>
            <dt>Learn</dt><dd v-html="week.learn" />
            <dt>Build</dt><dd v-html="week.build" />
            <dt>Move on when</dt><dd v-html="week.done" />
          </dl>
          <button type="button" :class="isDone ? 'quiet' : 'solid'" @click="toggle">
            {{ isDone ? `Untick week ${open}` : `Tick off week ${open}` }}
          </button>
        </div>
      </div>
    </section>

    <section class="starts" aria-labelledby="starts-title">
      <h2 id="starts-title">Where are you now?</h2>
      <ul>
        <li v-for="[who, where, link] in starts" :key="link">
          <a :href="withBase(link)"><span>{{ who }}</span><strong>{{ where }}</strong></a>
        </li>
      </ul>
    </section>

    <section class="shelves" aria-labelledby="shelves-title">
      <h2 id="shelves-title">What’s inside</h2>
      <dl>
        <div v-for="[name, link, text] in shelves" :key="link + name">
          <dt><a :href="withBase(link)">{{ name }}</a></dt>
          <dd>{{ text }}</dd>
        </div>
      </dl>
    </section>
  </div>
</template>
