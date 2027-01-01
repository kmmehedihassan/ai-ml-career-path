<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { data } from './content.data.js'
import { grade, practised } from './habit.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'

// With a list of questions, the quiz runs those, in order, and hides the topic menu.
// With cards, it is a short round inside the Today page.
const props = defineProps({ questions: Array, cards: Array })
const emit = defineEmits(['answered', 'finish', 'close'])
const ROUND = 10
const all = data.topics.flatMap((t) => t.cards.map((c) => ({ ...c, topic: t.name })))
const topic = ref('Everything')
const round = ref([])
const at = ref(0)
const shown = ref(false)
const missed = ref([])       // in this round
const review = ref([])       // kept between visits
const answer = ref(null)
const question = ref(null)

const card = computed(() => round.value[at.value])
const finished = computed(() => round.value.length > 0 && at.value >= round.value.length)
const reviewCards = computed(() => all.filter((c) => review.value.includes(c.q)))

function shuffle(list) {
  const a = [...list]
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[a[i], a[j]] = [a[j], a[i]]
  }
  return a
}

function start(from) {
  if ((props.cards || props.questions) && !from) {
    round.value = props.cards || props.questions.map((q) => all.find((c) => c.text === q))
    at.value = 0
    shown.value = false
    missed.value = []
    return
  }
  const pool = from || (topic.value === 'Everything' ? all : all.filter((c) => c.topic === topic.value))
  round.value = shuffle(pool).slice(0, ROUND)
  at.value = 0
  shown.value = false
  missed.value = []
}

async function reveal() {
  shown.value = true
  await nextTick()
  answer.value?.focus()
}

async function mark(knew) {
  const q = card.value.q
  const rest = review.value.filter((x) => x !== q)
  review.value = knew ? rest : [...rest, q]
  write('quiz:review', review.value)
  if (!knew) missed.value.push(card.value)
  grade(q, knew)
  practised('')
  emit('answered')
  at.value++
  if (finished.value) emit('finish')
  shown.value = false
  await nextTick()
  question.value?.focus()
}

watch(() => [props.questions, props.cards], () => start())
onMounted(() => {
  review.value = read('quiz:review', [])
  start()
})
</script>

<template>
  <div class="quiz">
    <div v-if="!questions && !props.cards" class="quiz-bar">
      <label>
        Topic
        <select v-model="topic" @change="start()">
          <option>Everything</option>
          <option v-for="t in data.topics" :key="t.name">{{ t.name }}</option>
        </select>
      </label>
      <button v-if="reviewCards.length" type="button" class="quiet" @click="start(reviewCards)">
        Review {{ reviewCards.length }} you missed
      </button>
    </div>

    <div v-if="card" class="quiz-card">
      <p class="quiz-count">Question {{ at + 1 }} of {{ round.length }}, {{ card.from || card.topic }}</p>
      <div ref="question" tabindex="-1" class="quiz-question" v-html="card.q" />
      <button v-if="!shown" type="button" class="solid" @click="reveal">Show the answer</button>
      <template v-else>
        <div ref="answer" tabindex="-1" class="quiz-answer" v-html="card.a" />
        <div class="quiz-actions">
          <button type="button" class="solid" @click="mark(true)">I knew it</button>
          <button type="button" class="quiet" @click="mark(false)">I missed it</button>
        </div>
      </template>
    </div>

    <div v-else-if="finished" class="quiz-card">
      <Doel quiet :mood="missed.length ? 'happy' : 'cheer'" :size="92" />
      <div ref="question" tabindex="-1" class="quiz-question">You knew {{ round.length - missed.length }} of {{ round.length }}.</div>
      <template v-if="missed.length">
        <p>These come back tomorrow on the Today page. Known ones wait longer each time.</p>
        <ul><li v-for="c in missed" :key="c.q" v-html="c.q" /></ul>
      </template>
      <p v-else>Nothing missed. They will wait longer before they come back.</p>
      <button v-if="props.cards" type="button" class="solid" @click="emit('close')">Done</button>
      <button v-else type="button" class="solid" @click="start()">{{ questions ? 'Start again' : 'Start a new round' }}</button>
      <button v-if="questions && missed.length" type="button" class="quiet" @click="start([...missed])">Only the ones I missed</button>
    </div>
  </div>
</template>
