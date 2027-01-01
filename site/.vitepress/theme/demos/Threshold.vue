<script setup>
import { computed, ref } from 'vue'
import Plot from './Plot.vue'

const cut = ref(0.5)
const spam = [0.97, 0.95, 0.93, 0.9, 0.88, 0.86, 0.83, 0.8, 0.77, 0.73, 0.7, 0.66, 0.62, 0.57, 0.53, 0.47, 0.42, 0.36, 0.3, 0.22]
const fine = [0.02, 0.03, 0.05, 0.06, 0.08, 0.09, 0.11, 0.12, 0.14, 0.15, 0.17, 0.19, 0.2, 0.22, 0.24, 0.26, 0.28, 0.3, 0.32, 0.34, 0.37, 0.39, 0.42, 0.45, 0.48, 0.51, 0.55, 0.6, 0.65, 0.72, 0.79, 0.87]
const caught = computed(() => spam.filter((s) => s >= cut.value).length)
const wrong = computed(() => fine.filter((s) => s >= cut.value).length)
const precision = computed(() => (caught.value + wrong.value ? caught.value / (caught.value + wrong.value) : 1))
const recall = computed(() => caught.value / spam.length)
const spread = (i) => ((i * 7) % 5) * 0.11 - 0.22
</script>

<template>
  <div class="controls">
    <label>Call it spam from a score of <output>{{ cut.toFixed(2) }}</output>
      <input v-model.number="cut" type="range" min="0.05" max="0.95" step="0.01"></label>
  </div>
  <Plot :x="[0, 1]" :y="[-0.6, 1.6]" :height="230" :x-ticks="[0, 0.5, 1]" x-label="Score from the model" label="Spam and normal emails placed by score, with a movable threshold">
    <template #default="{ X, Y }">
      <rect :x="X(cut)" y="4" :width="X(1) - X(cut) + 8" height="176" class="zone" />
      <line :x1="X(cut)" :x2="X(cut)" y1="4" y2="180" class="cut" />
      <text :x="X(0)" :y="Y(1.38)" class="plot-strong">Really spam</text>
      <text :x="X(0)" :y="Y(-0.52)" class="plot-strong">Really fine</text>
      <rect v-for="(s, i) in spam" :key="`s${i}`" :x="X(s) - 5" :y="Y(1 + spread(i)) - 5" width="10" height="10" :class="s >= cut ? 'f-red' : 'hollow-red'" />
      <circle v-for="(s, i) in fine" :key="i" :cx="X(s)" :cy="Y(0.12 + spread(i))" r="5.5" :class="s >= cut ? 'f-blue' : 'hollow-blue'" />
    </template>
  </Plot>
  <div class="meters">
    <div><span>Precision: of those flagged, how many are spam?</span><meter min="0" max="1" :value="precision" /><b>{{ Math.round(precision * 100) }}%</b></div>
    <div><span>Recall: of all the spam, how much was caught?</span><meter class="red" min="0" max="1" :value="recall" /><b>{{ Math.round(recall * 100) }}%</b></div>
  </div>
  <p class="verdict" aria-live="polite">{{ caught }} of {{ spam.length }} spam emails caught. {{ wrong }} good {{ wrong === 1 ? 'email' : 'emails' }} lost. Which mistake is worse for your users?</p>
</template>
