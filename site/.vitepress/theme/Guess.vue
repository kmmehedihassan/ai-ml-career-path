<script setup>
// What the code prints, covered until you have guessed.
import { computed, ref } from 'vue'
import { known, lesson } from './lesson.js'
import { useWords } from './words.js'

const words = useWords()
const looked = ref(false)
const covered = computed(() => Boolean(lesson.path) && !known.value && !looked.value)
</script>

<template>
  <div class="guess" :class="{ covered }">
    <button v-if="covered" type="button" @click="looked = true">
      <strong>{{ words.guess }}</strong><span>{{ words.think }}</span><b>{{ words.look }}</b>
    </button>
    <div :inert="covered || undefined" :aria-hidden="covered || undefined"><slot /></div>
  </div>
</template>
