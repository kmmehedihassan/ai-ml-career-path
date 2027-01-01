<script setup>
import { computed, ref } from 'vue'
import Plot from './Plot.vue'

const rate = ref(0.08)
const steps = ref(1)
const loss = (w) => 2.5 * (w - 2) ** 2
const path = computed(() => {
  const p = [0]
  for (let i = 0; i < steps.value; i++) p.push(p.at(-1) - rate.value * 5 * (p.at(-1) - 2))
  return p
})
const curve = Array.from({ length: 121 }, (_, i) => -2 + i / 15).map((w) => [w, loss(w)])
const verdict = computed(() => {
  const r = rate.value
  if (r < 0.03) return 'Tiny steps. It will get there, slowly.'
  if (r <= 0.17) return 'Good. It slides down and settles.'
  if (r <= 0.23) return 'Almost perfect for this bowl: it lands at the bottom at once.'
  if (r < 0.39) return 'It jumps over the bottom and bounces, but still settles.'
  if (r <= 0.405) return 'It bounces for ever and never settles.'
  return 'Each jump lands higher than the last. This is how a loss becomes NaN.'
})
</script>

<template>
  <div class="controls">
    <label>Learning rate <output>{{ rate.toFixed(2) }}</output>
      <input v-model.number="rate" type="range" min="0.01" max="0.45" step="0.01"></label>
    <div class="demo-buttons">
      <button type="button" class="solid" :disabled="steps >= 30" @click="steps++">Take a step</button>
      <button type="button" class="quiet" @click="steps = Math.min(30, steps + 10)">Take 10</button>
      <button type="button" class="quiet" @click="steps = 0">Restart</button>
    </div>
  </div>
  <Plot :x="[-2, 6]" :y="[-2, 42]" :y-ticks="[0, 20, 40]" :x-ticks="[-2, 0, 2, 4, 6]" x-label="The weight, w" y-label="Loss" label="A bowl-shaped loss curve with the path of gradient descent">
    <template #default="{ X, Y, line }">
      <path :d="line(curve)" class="s-soft" />
      <path :d="line(path.map((w) => [w, loss(w)]))" class="s-blue thin" />
      <circle v-for="(w, i) in path" :key="i" :cx="X(w)" :cy="Y(loss(w))" :r="i === path.length - 1 ? 8 : 4.5" :class="i === path.length - 1 ? 'f-red' : 'f-blue'" />
    </template>
  </Plot>
  <p class="verdict" aria-live="polite"><strong>After {{ steps }} {{ steps === 1 ? 'step' : 'steps' }} the loss is {{ loss(path.at(-1)) > 9999 ? 'enormous' : loss(path.at(-1)).toFixed(2) }}.</strong> {{ verdict }}</p>
</template>
