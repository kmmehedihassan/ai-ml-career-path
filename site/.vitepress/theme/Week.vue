<script setup>
// One week, one step at a time.
import { computed, nextTick, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { confetti } from './confetti.js'
import { data } from './content.data.js'
import { allWeeks, habit, hasStep, load, markStep } from './habit.js'
import Doel from './Doel.vue'
import KindIcon from './KindIcon.vue'
import Scene from './Scene.vue'
import StepCard from './StepCard.vue'

const props = defineProps({ n: Number })
const week = allWeeks[props.n - 1]
const phase = data.phases.findIndex((p) => p.weeks.includes(week))
const open = ref(0)
const list = ref(null)

const count = computed(() => week.steps.filter((s) => hasStep(week, s)).length)
const finished = computed(() => count.value === week.steps.length)
const hoursLeft = computed(() => week.steps.filter((s) => !hasStep(week, s)).reduce((sum, s) => sum + s.hours, 0))
const say = computed(() => (finished.value ? `Week ${week.n} is done! Look how far you walked.`
  : count.value ? `${count.value} of ${week.steps.length} done. About ${hoursLeft.value} hours to go.`
    : 'Do only the first step today. The rest can wait.'))

async function tick(step, i) {
  const now = !hasStep(week, step)
  markStep(week, step, now)
  if (!now) return
  if (finished.value) { open.value = -1; confetti(); return }
  open.value = week.steps.findIndex((s, j) => j > i && !hasStep(week, s))
  if (open.value < 0) open.value = week.steps.findIndex((s) => !hasStep(week, s))
  await nextTick()
  list.value?.children[open.value]?.scrollIntoView({ block: 'nearest', behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
}

onMounted(() => {
  load()
  open.value = finished.value ? -1 : week.steps.findIndex((s) => !hasStep(week, s))
})
</script>

<template>
  <div class="week-page">
    <header :class="{ night: phase === 5 }">
      <Scene :n="phase" />
      <div>
        <p>{{ data.phases[phase].name }}</p>
        <h1>Week {{ week.n }}: {{ week.title }}</h1>
      </div>
    </header>
    <div class="week-body">
      <div class="week-steps">
        <p class="week-idea" v-html="week.idea" />
        <ol ref="list">
          <li v-for="(s, i) in week.steps" :key="s.key" :class="{ done: hasStep(week, s), open: open === i }">
            <button type="button" class="step-line" :aria-expanded="open === i" @click="open = open === i ? -1 : i">
              <span class="step-dot"><svg v-if="hasStep(week, s)" viewBox="0 0 20 20" width="18" height="18" aria-hidden="true"><path d="M4 11l4 4 8-10" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" /></svg><template v-else>{{ i + 1 }}</template></span>
              <template v-if="open !== i">
                <KindIcon :kind="s.kind" :size="28" />
                <span class="step-name"><strong>{{ s.kind }}:</strong> {{ s.name }}<span v-if="hasStep(week, s)" class="hidden-text"> (done)</span></span>
                <span class="step-hours">{{ s.hours }} h</span>
              </template>
              <span v-else class="step-name">Step {{ i + 1 }} of {{ week.steps.length }}</span>
            </button>
            <StepCard v-if="open === i" :step="s" :done="hasStep(week, s)" @tick="tick(s, i)" />
          </li>
        </ol>
      </div>
      <aside>
        <div class="today-hello"><Doel quiet :mood="finished ? 'cheer' : 'happy'" :size="92" /><p class="bubble" aria-live="polite">{{ say }}</p></div>
        <progress :max="week.steps.length" :value="count" :aria-label="`${count} of ${week.steps.length} steps done`" />
        <h2>Move on when</h2>
        <p v-html="week.done" />
        <div v-if="week.notes" class="week-notes" v-html="week.notes" />
        <a v-if="finished && week.n < 36" class="solid" :href="withBase(`/week/${week.n + 1}`)">Start week {{ week.n + 1 }}</a>
      </aside>
    </div>
    <nav class="week-nav" aria-label="Weeks">
      <a v-if="week.n > 1" :href="withBase(`/week/${week.n - 1}`)">Week {{ week.n - 1 }}</a>
      <a :href="withBase('/#path')">See all 36 weeks</a>
      <a v-if="week.n < 36" :href="withBase(`/week/${week.n + 1}`)">Week {{ week.n + 1 }}: {{ allWeeks[week.n].title }}</a>
    </nav>
  </div>
</template>
