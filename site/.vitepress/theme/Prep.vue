<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { read, write } from './store.js'
import Quiz from './Quiz.vue'

const LEVELS = ['Not yet', 'Roughly', 'Yes, out loud']
const ready = ref(false)        // a choice made before the page is awake would be lost, so wait
const role = ref('ai')
const days = ref(7)
const rated = ref({ ai: {}, ml: {} })    // skill title -> 0, 1 or 2
const checked = ref({})                  // shared with the page for each role

const job = computed(() => data.roles[role.value])
const plan = computed(() => job.value.plans.find((p) => p.days === days.value))
const ratings = computed(() => job.value.skills.map((s) => ({ ...s, level: rated.value[role.value][s.title] })))
const answered = computed(() => ratings.value.filter((s) => s.level !== undefined))
const score = computed(() => Math.round((answered.value.reduce((sum, s) => sum + s.level, 0) / (ratings.value.length * 2)) * 100))
const complete = computed(() => answered.value.length === ratings.value.length)
const weakest = computed(() => ratings.value.filter((s) => s.level < 2).sort((a, b) => a.level - b.level).slice(0, 3))
const has = (step) => (checked.value[job.value.page] || []).includes(step.key)

function save() {
  write('prep', { role: role.value, days: days.value, rated: rated.value })
}
function rate(title, level) {
  rated.value[role.value][title] = level
  save()
}
function tick(step) {
  const page = job.value.page
  const list = checked.value[page] || []
  checked.value = { ...checked.value, [page]: has(step) ? list.filter((k) => k !== step.key) : [...list, step.key] }
  write(`checks:${page}`, checked.value[page])
}

onMounted(() => {
  ready.value = true
  const saved = read('prep', null)
  if (saved) { role.value = saved.role; days.value = saved.days; rated.value = { ai: {}, ml: {}, ...saved.rated } }
  checked.value = Object.fromEntries(Object.values(data.roles).map((r) => [r.page, read(`checks:${r.page}`, [])]))
})
</script>

<template>
  <div class="prep">
    <form class="finder prep-choice" aria-label="Your interview" @change="save" @submit.prevent>
      <fieldset :disabled="!ready">
        <legend>Which job?</legend>
        <label v-for="(r, id) in data.roles" :key="id"><input v-model="role" type="radio" name="role" :value="id"><span>{{ r.name }}</span></label>
      </fieldset>
      <fieldset :disabled="!ready">
        <legend>Days until the interview</legend>
        <label v-for="d in [3, 7, 14]" :key="d"><input v-model.number="days" type="radio" name="days" :value="d"><span>{{ d }}</span></label>
      </fieldset>
      <div class="prep-job">
        <p><strong>The job.</strong> <span v-html="job.job" /></p>
        <p><strong>What they check.</strong> <span v-html="job.checks" /></p>
      </div>
    </form>

    <h2 id="check-yourself">Check yourself</h2>
    <p>Could you explain each one in two minutes, without notes? Be honest. Nobody else sees this.</p>
    <ul class="skills">
      <li v-for="s in ratings" :key="role + s.title">
        <div><strong v-html="s.title" /><span v-html="s.rest" /></div>
        <div class="finder-row" role="radiogroup" :aria-label="s.title">
          <label v-for="(text, level) in LEVELS" :key="text">
            <input type="radio" :name="role + s.title" :disabled="!ready" :checked="s.level === level" @change="rate(s.title, level)"><span>{{ text }}</span>
          </label>
        </div>
      </li>
    </ul>
    <div class="ready" aria-live="polite">
      <template v-if="complete">
        <p class="ready-score"><strong>{{ score }}% ready</strong><meter min="0" max="100" :value="score">{{ score }}%</meter></p>
        <template v-if="weakest.length">
          <p>Start with {{ weakest.length === 1 ? 'this' : 'these' }}:</p>
          <ol><li v-for="s in weakest" :key="s.title"><strong v-html="s.title" />, in <span v-html="s.link" /></li></ol>
        </template>
        <p v-else>You say you can explain everything. Prove it with the questions below.</p>
        <p class="ready-note">This is your own opinion, not a test. The questions are a better judge.</p>
      </template>
      <p v-else>{{ answered.length }} of {{ ratings.length }} rated. Your weakest topics appear here when you finish.</p>
    </div>

    <h2 id="questions">Twelve questions</h2>
    <p>Say each answer out loud before you look.</p>
    <Quiz :questions="job.questions" />

    <h2 id="plan">Your {{ days }}-day plan</h2>
    <p>About two hours a day.</p>
    <ul class="prep-plan">
      <li v-for="step in plan.steps" :key="step.key">
        <label><input type="checkbox" :checked="has(step)" @change="tick(step)"><span v-html="step.html" /></label>
      </li>
    </ul>
    <p>On the full page you also get a two-minute project script and tips for the day: <a :href="withBase(job.link)">{{ job.name }} prep</a>.</p>
    <p v-if="role === 'ai'">More than two weeks? Follow <a :href="withBase(`${job.link}#more-than-two-weeks-the-ten-steps-in-order`)">the ten steps, in order</a>.</p>
  </div>
</template>
