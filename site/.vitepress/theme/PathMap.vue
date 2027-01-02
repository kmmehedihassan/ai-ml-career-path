<script setup>
// The 36 weeks as a walk through one day. Each stone is a week.
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { currentWeek, habit } from './habit.js'
import Doel from './Doel.vue'
import Scene from './Scene.vue'

// The walk turns around at the end of each row, like a path up a hill.
const back = (row) => row % 2 === 1
const spot = (row, i, count) => {
  const x = 7 + ((i + 0.5) / count) * 86
  return { x: back(row) ? 100 - x : x, y: 70 + 9 * Math.sin(i * 1.9 + row) }
}
function road(row, count) {
  const points = Array.from({ length: count }, (_, i) => spot(row, i, count))
  const [start, end] = back(row) ? [97, 3] : [3, 97]
  const all = [...(row ? [{ x: start, y: 0 }, { x: start, y: 40 }] : [{ x: 0, y: 74 }]), ...points, ...(row < 5 ? [{ x: end, y: 82 }, { x: end, y: 101 }] : [{ x: end, y: 74 }])]
  let d = `M${all[0].x} ${all[0].y}`
  for (let i = 1; i < all.length - 1; i++) d += ` Q${all[i].x} ${all[i].y} ${(all[i].x + all[i + 1].x) / 2} ${(all[i].y + all[i + 1].y) / 2}`
  return `${d} L${all.at(-1).x} ${all.at(-1).y}`
}
const isHere = (w) => habit.ready && w.n === currentWeek.value.n
</script>

<template>
  <ol class="walk">
    <li v-for="(phase, row) in data.phases" :key="phase.name" :class="{ night: row === 5 }">
      <Scene :n="row" />
      <svg class="road" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path :d="road(row, phase.weeks.length)" /><path class="dash" :d="road(row, phase.weeks.length)" /></svg>
      <div class="walk-head">
        <h3>{{ phase.name }}</h3>
        <p v-html="phase.outcome" />
      </div>
      <ol class="stones" :aria-label="`${phase.name}, weeks ${phase.weeks[0].n} to ${phase.weeks.at(-1).n}`">
        <li v-for="(w, i) in phase.weeks" :key="w.n" :style="{ left: `${spot(row, i, phase.weeks.length).x}%`, top: `${spot(row, i, phase.weeks.length).y}%` }" :class="{ here: isHere(w) }">
          <Doel v-if="isHere(w)" quiet :size="58" />
          <a :href="withBase(w.link)" :class="{ done: habit.weeks.includes(w.n) }" :aria-label="`Week ${w.n}: ${w.title}${habit.weeks.includes(w.n) ? ', done' : isHere(w) ? ', you are here' : ''}`">
            <svg v-if="habit.weeks.includes(w.n)" viewBox="0 0 20 20" width="20" height="20" aria-hidden="true"><path d="M4 11l4 4 8-10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /></svg>
            <template v-else>{{ w.n }}</template>
            <span aria-hidden="true">{{ w.title }}</span>
          </a>
        </li>
      </ol>
      <p v-if="row === 5" class="arrived">Your first AI job</p>
    </li>
  </ol>
</template>
