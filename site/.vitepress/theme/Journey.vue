<script setup>
// The learning curve from START-HERE, with a dot on the chosen week.
import { computed } from 'vue'
import Plot from './demos/Plot.vue'

const open = defineModel({ type: Number })
const feel = [[1, 45], [2.5, 62], [4, 34], [6, 46], [8, 62], [10.5, 38], [13, 52], [16, 70], [17.5, 42], [20, 58], [23, 76], [26, 70], [28, 58], [30, 74], [33, 82], [34.5, 60], [36, 88]]
const ease = (t) => (1 - Math.cos(Math.PI * t)) / 2
function felt(w) {
  const i = Math.max(1, feel.findIndex(([x]) => x >= w))
  const [[a, p], [b, q]] = [feel[i - 1], feel[i]]
  return p + (q - p) * ease((w - a) / (b - a))
}
const skill = (w) => 4 + 88 * ((w - 1) / 35) ** 0.95
const xs = Array.from({ length: 351 }, (_, i) => 1 + i / 10)
const messages = [
  [2, 'The start is fun. Everything is new, and small things work.'],
  [5, 'The first dip: errors everywhere. This is normal, and it passes.'],
  [9, 'It starts to click. You can build small things that are really yours.'],
  [11, 'The maths dip: symbols look scary. Replace them with numbers.'],
  [16, 'Your models work, and you know how to check them.'],
  [18, 'The backpropagation dip: nobody gets it the first time.'],
  [26, 'The exciting part: you build things people have heard of.'],
  [28, 'The deployment dip: it works only on your computer.'],
  [33, 'Strangers can use your work. This is what employers want to see.'],
  [35, 'The interview dip: each bad one makes the next one better.'],
  [36, 'Look back at week 1. You have come a long way.'],
]
const message = computed(() => messages.find(([until]) => open.value <= until)[1])
</script>

<template>
  <div class="journey">
    <Plot :x="[0.5, 36.5]" :y="[0, 100]" :height="226" :x-ticks="[1, 8, 16, 20, 26, 30, 36]" label="Two lines over 36 weeks: real skill rises steadily, and how it feels goes up and down">
      <template #default="{ X, Y, line, width }">
        <path :d="line(xs.map((w) => [w, skill(w)]))" class="s-blue" />
        <path :d="line(xs.map((w) => [w, felt(w)]))" class="s-red" />
        <text :x="X(width > 600 ? 12.2 : 13)" :y="Y(12)" class="plot-strong">What you can really do</text>
        <text :x="X(4.7)" :y="Y(76)" class="plot-strong">How it feels</text>
        <line :x1="X(open)" :x2="X(open)" :y1="Y(0)" :y2="Y(100)" class="cut" />
        <circle :cx="X(open)" :cy="Y(skill(open))" r="6" class="f-blue" />
        <circle :cx="X(open)" :cy="Y(felt(open))" r="8" class="f-red" />
        <rect v-for="w in 36" :key="w" :x="X(w - 0.5)" y="4" :width="X(1) - X(0)" height="200" fill="transparent" class="pick" @click="open = w" />
      </template>
    </Plot>
    <p class="journey-note" aria-live="polite"><strong>Week {{ open }}.</strong> {{ message }} <span>An illustration, not measured data.</span></p>
  </div>
</template>
