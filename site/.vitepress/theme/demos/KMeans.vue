<script setup>
import { computed, ref } from 'vue'
import Plot from './Plot.vue'

function rng(seed) { return () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647 } }
const r = rng(42)
const normal = () => Math.sqrt(-2 * Math.log(r())) * Math.cos(2 * Math.PI * r())
const points = [[-2, -1], [2, -0.8], [0.1, 1.7]].flatMap(([x, y]) => Array.from({ length: 26 }, () => [x + normal() * 0.6, y + normal() * 0.45]))
const begin = [[-0.4, 1.9], [0.5, 2.3], [0.9, 1.1]]
const flags = ref(begin)
const moves = ref(0)
const settled = ref(false)
const group = (p) => flags.value.map((f) => (f[0] - p[0]) ** 2 + (f[1] - p[1]) ** 2).reduce((best, d, i, all) => (d < all[best] ? i : best), 0)
const groups = computed(() => points.map(group))
const spread = computed(() => points.reduce((s, p, i) => s + Math.hypot(p[0] - flags.value[groups.value[i]][0], p[1] - flags.value[groups.value[i]][1]), 0) / points.length)

function move() {
  const next = flags.value.map((f, k) => {
    const mine = points.filter((_, i) => groups.value[i] === k)
    return mine.length ? [0, 1].map((d) => mine.reduce((s, p) => s + p[d], 0) / mine.length) : f
  })
  settled.value = next.every((f, k) => Math.hypot(f[0] - flags.value[k][0], f[1] - flags.value[k][1]) < 1e-6)
  if (!settled.value) { flags.value = next; moves.value++ }
}
function restart(random) {
  flags.value = random ? begin.map(() => [Math.random() * 6 - 3, Math.random() * 4.4 - 1.8]) : begin
  moves.value = 0
  settled.value = false
}
const names = ['blue', 'red', 'gold']
const shape = (x, y, k, s) => [`M${x - s},${y}a${s},${s} 0 1,0 ${2 * s},0a${s},${s} 0 1,0 ${-2 * s},0`, `M${x - s},${y - s}h${2 * s}v${2 * s}h${-2 * s}z`, `M${x},${y - s * 1.2}L${x + s * 1.2},${y + s}H${x - s * 1.2}z`][k]
</script>

<template>
  <Plot :x="[-3.8, 3.8]" :y="[-2.5, 3.1]" :height="300" label="Three groups of points and three movable flags">
    <template #default="{ X, Y }">
      <path v-for="(p, i) in points" :key="i" :d="shape(X(p[0]), Y(p[1]), groups[i], 4.5)" :class="`f-${names[groups[i]]}`" opacity="0.75" />
      <path v-for="(f, k) in flags" :key="`f${k}`" :d="shape(X(f[0]), Y(f[1]), k, 11)" :class="`f-${names[k]} flag`" />
    </template>
  </Plot>
  <div class="demo-buttons">
    <button type="button" class="solid" :disabled="settled" @click="move">Move the flags</button>
    <button type="button" class="quiet" @click="restart(true)">Random start</button>
    <button type="button" class="quiet" @click="restart(false)">Restart</button>
  </div>
  <p class="verdict" aria-live="polite"><strong>{{ moves }} {{ moves === 1 ? 'move' : 'moves' }}, average distance {{ spread.toFixed(2) }}.</strong> {{ settled ? 'The flags have stopped moving. Try a random start: does it always end in the same place?' : 'Each point takes the colour of its nearest flag. Then each flag moves to the middle of its crowd.' }}</p>
</template>
