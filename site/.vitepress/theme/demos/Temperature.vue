<script setup>
import { computed, ref } from 'vue'

const t = ref(1)
const scores = [['hot', 2.4], ['ready', 1.9], ['cold', 1.1], ['lovely', 0.5], ['purple', -1]]
const picks = ref([])
const odds = computed(() => {
  const e = scores.map(([w, s]) => [w, Math.exp(s / t.value)])
  const sum = e.reduce((a, [, v]) => a + v, 0)
  return e.map(([w, v]) => [w, v / sum])
})
function write() {
  picks.value = Array.from({ length: 12 }, () => {
    let r = Math.random()
    for (const [w, p] of odds.value) if ((r -= p) <= 0) return w
    return scores[0][0]
  })
}
</script>

<template>
  <div class="controls">
    <label>Temperature <output>{{ t.toFixed(1) }}</output>
      <input v-model.number="t" type="range" min="0.2" max="3" step="0.1" @input="picks = []"></label>
  </div>
  <p class="sentence">The tea is <span class="blank">...</span></p>
  <div class="meters">
    <div v-for="[word, p] in odds" :key="word"><span>{{ word }}</span><meter min="0" max="1" :value="p" /><b>{{ p < 0.005 ? '<1' : Math.round(p * 100) }}%</b></div>
  </div>
  <div class="demo-buttons"><button type="button" class="solid" @click="write">Let it choose 12 times</button></div>
  <p class="verdict" aria-live="polite">{{ picks.length ? picks.join(', ') : t < 0.5 ? 'Low temperature: almost always the same safe word.' : t > 1.8 ? 'High temperature: even "purple" gets a chance.' : 'The likely words win most of the time.' }}</p>
</template>
