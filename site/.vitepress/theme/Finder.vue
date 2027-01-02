<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { habit } from './habit.js'
import { read, write } from './store.js'

const weeks = data.phases.flatMap((p) => p.weeks)
const code = ref('')
const goal = ref('unsure')
const hours = ref(10)
const now = ref(null)

const levels = [
  ['none', 'I have never coded'],
  ['some', 'I know some Python'],
  ['job', 'I code for a living'],
  ['ml', 'I know basic ML'],
]
const goals = [
  ['ai', 'Build products with AI'],
  ['ml', 'Train my own models'],
  ['unsure', 'Not sure yet'],
]

const plan = computed(() => {
  if (!code.value) return null
  const fast = code.value === 'job'
  const start = { none: 1, some: 5, job: 9, ml: goal.value === 'ai' ? 21 : 17 }[code.value]
  const total = fast ? 12 * 12 : (37 - start) * 10
  const length = Math.ceil(total / hours.value)
  const end = now.value && new Date(now.value.getTime() + length * 7 * 864e5)
  const first = {
    none: ['Follow your first seven days', '/roadmap/first-week'],
    some: ['Put your code on GitHub in week 5', weeks[4].link],
    job: ['Open the 12-week fast track', '/roadmap/fast-track'],
    ml: [`Open week ${start}: ${weeks[start - 1].title}`, weeks[start - 1].link],
  }[code.value]
  const focus = fast ? 'You already know how to ship. Spend your extra time on evaluation, in week 6 of the track.' : {
    ai: 'Give extra time to weeks 21 to 26. Evaluation in week 24 matters most.',
    ml: start > 9 ? 'Go back to lessons 3 and 4 if metrics or leakage feel shaky, and choose the ML track in week 31.' : 'Give extra time to weeks 9 to 20, and to project 2.',
    unsure: start > 9 ? 'You don’t have to choose yet. You can pick a track in week 31.' : 'You don’t have to choose yet. The first 20 weeks suit every role.',
  }[goal.value]
  return { fast, start, length, end: end?.toLocaleDateString('en', { month: 'long', year: 'numeric' }), first, focus }
})

function save() {
  habit.finder = { code: code.value, goal: goal.value, hours: hours.value }
  write('finder', { code: code.value, goal: goal.value, hours: hours.value })
}
onMounted(() => {
  now.value = new Date()
  const saved = read('finder', null)
  if (saved) { code.value = saved.code; goal.value = saved.goal; hours.value = saved.hours }
})
</script>

<template>
  <form class="finder" aria-label="Find where to start" @change="save" @submit.prevent>
    <fieldset :disabled="!now">
      <legend>Where are you now?</legend>
      <label v-for="[id, text] in levels" :key="id"><input v-model="code" type="radio" name="code" :value="id"><span>{{ text }}</span></label>
    </fieldset>
    <fieldset :disabled="!now">
      <legend>What do you want to do?</legend>
      <label v-for="[id, text] in goals" :key="id"><input v-model="goal" type="radio" name="goal" :value="id"><span>{{ text }}</span></label>
    </fieldset>
    <fieldset :disabled="!now">
      <legend>Hours you can study each week</legend>
      <label v-for="h in [5, 10, 15, 20]" :key="h"><input v-model.number="hours" type="radio" name="hours" :value="h"><span>{{ h }}</span></label>
    </fieldset>
    <div class="finder-plan" aria-live="polite">
      <template v-if="plan">
        <p><strong>{{ plan.fast ? 'Take the fast track.' : `Start at week ${plan.start}.` }}</strong>
          About {{ plan.length }} weeks<template v-if="plan.end">, so you would finish around {{ plan.end }}</template>.</p>
        <p>{{ plan.focus }}</p>
        <a class="solid" :href="withBase(plan.first[1])">{{ plan.first[0] }}</a>
      </template>
      <p v-else>Choose where you are now, and your plan appears here.</p>
    </div>
  </form>
</template>
