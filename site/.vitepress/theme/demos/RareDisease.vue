<script setup>
import { computed, ref } from 'vue'

const sickPer1000 = ref(10)
const falseRate = ref(9)
const caught = computed(() => Math.round(sickPer1000.value * 0.9))
const falseAlarms = computed(() => Math.round((1000 - sickPer1000.value) * falseRate.value / 100))
const chance = computed(() => caught.value / Math.max(1, caught.value + falseAlarms.value))
const people = computed(() => {
  const list = Array(1000).fill('healthy')
  list.fill('caught', 0, caught.value)
  list.fill('missed', caught.value, sickPer1000.value)
  list.fill('alarm', sickPer1000.value, sickPer1000.value + falseAlarms.value)
  return list
})
</script>

<template>
  <div class="controls">
    <label>Sick people in every 1,000 <output>{{ sickPer1000 }}</output>
      <input v-model.number="sickPer1000" type="range" min="1" max="500" step="1"></label>
    <label>Healthy people wrongly flagged <output>{{ falseRate }}%</output>
      <input v-model.number="falseRate" type="range" min="0" max="20" step="1"></label>
  </div>
  <svg viewBox="0 0 500 202" class="people" role="img" :aria-label="`${caught} sick people test positive and ${falseAlarms} healthy people test positive`">
    <rect v-for="(p, i) in people" :key="i" :x="(i % 50) * 10 + 1" :y="Math.floor(i / 50) * 10 + 1" width="7.5" height="7.500" rx="1.5" :class="p" />
  </svg>
  <ul class="legend">
    <li><i class="key red" />{{ caught }} sick, test positive</li>
    <li><i class="key gold" />{{ falseAlarms }} healthy, test positive</li>
    <li><i class="key soft" />{{ sickPer1000 - caught }} sick, missed</li>
  </ul>
  <p class="verdict" aria-live="polite"><strong>You test positive. The chance that you are sick is {{ Math.round(chance * 100) }}%.</strong> The test finds 90% of sick people in every case. Only how rare the disease is, and the false alarms, have changed.</p>
</template>
