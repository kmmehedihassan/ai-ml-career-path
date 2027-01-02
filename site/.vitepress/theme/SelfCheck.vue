<script setup>
// The questions at the end of a lesson. What you answer here decides when a question comes back on the Today page.
import { computed, nextTick, ref } from 'vue'
import { useData, useRoute } from 'vitepress'
import { data } from './content.data.js'
import { grade, practised } from './habit.js'
import { useWords } from './words.js'
import Doel from './Doel.vue'

const route = useRoute()
const { site } = useData()
const words = useWords()
const path = route.path.replace(site.value.base, '/').replace(/\.html$/, '')
const cards = data.checks[path]?.cards || []
const at = ref(0)
const shown = ref(false)
const knew = ref(0)
const box = ref(null)
const card = computed(() => cards[at.value])

async function show() {
  shown.value = true
  await nextTick()
  box.value.querySelector('.quiz-answer').focus()
}
async function mark(yes) {
  grade(card.value.key, yes)
  practised('')
  if (yes) knew.value++
  shown.value = false
  at.value++
  await nextTick()
  box.value.querySelector('.quiz-question').focus()
}
function again() { at.value = 0; knew.value = 0; shown.value = false }
</script>

<template>
  <div ref="box" class="quiz-card self-check">
    <template v-if="card">
      <p class="quiz-count">{{ words.question(at + 1, cards.length) }}</p>
      <div tabindex="-1" class="quiz-question" v-html="card.q" />
      <template v-if="!shown">
        <p class="self-say">{{ words.say }}</p>
        <button type="button" class="solid" @click="show">{{ words.answer }}</button>
      </template>
      <template v-else>
        <div tabindex="-1" class="quiz-answer" v-html="card.a" />
        <div class="quiz-actions">
          <button type="button" class="solid" @click="mark(true)">{{ words.knew }}</button>
          <button type="button" class="quiet" @click="mark(false)">{{ words.missed }}</button>
        </div>
      </template>
    </template>
    <div v-else class="self-end">
      <Doel quiet :mood="knew === cards.length ? 'cheer' : 'happy'" :size="92" />
      <div>
        <div tabindex="-1" class="quiz-question">{{ words.score(knew, cards.length) }}</div>
        <p>{{ knew === cards.length ? words.all : words.some }}</p>
        <button type="button" class="linkish" @click="again">{{ words.again }}</button>
      </div>
    </div>
  </div>
</template>
