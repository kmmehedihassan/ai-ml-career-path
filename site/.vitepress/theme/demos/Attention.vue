<script setup>
import { computed, ref } from 'vue'

const words = ['The', 'cat', 'sat', 'because', 'it', 'was', 'tired']
// Toy scores chosen by hand to show the idea. Each word sees itself and earlier words only.
const scores = [
  [1], [1.2, 1.6], [0, 2.4, 1.2], [0, 0.6, 2, 1], [0, 4, 0.6, 0.3, 1.2], [0, 1.4, 0.3, 0.4, 2, 1], [0, 2.8, 0.4, 0.6, 2, 1, 1],
]
const notes = [
  'The first word has nothing to look back at.', '"cat" looks mostly at itself.', '"sat" asks: who sat? It looks at "cat".',
  '"because" looks at what happened before it.', '"it" asks: what am I? It looks back at "cat".',
  '"was" looks at the word it describes.', '"tired" asks: who is tired? "cat" and "it" both help.',
]
const at = ref(4)
const weights = computed(() => {
  const e = scores[at.value].map(Math.exp)
  const sum = e.reduce((a, b) => a + b, 0)
  return words.map((_, i) => (i < e.length ? e[i] / sum : null))
})
</script>

<template>
  <div class="attention" role="group" aria-label="Choose a word">
    <button v-for="(w, i) in words" :key="w" type="button" :aria-pressed="i === at" :class="{ on: i === at }" @click="at = i">
      <span class="attention-word">{{ w }}</span>
      <span class="attention-bar"><i :style="{ height: `${(weights[i] || 0) * 100}%` }" /></span>
      <span class="attention-share">{{ weights[i] === null ? 'hidden' : `${Math.round(weights[i] * 100)}%` }}</span>
    </button>
  </div>
  <p class="verdict" aria-live="polite"><strong>Looking from "{{ words[at] }}".</strong> {{ notes[at] }} Later words are hidden, because a writer can't see the future. The numbers are a toy example.</p>
</template>
