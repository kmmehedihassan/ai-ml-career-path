<script setup>
// On a lesson or an exercise: which step of your plan is this, and what comes after it?
import { computed, onMounted, ref, watch } from 'vue'
import { useData, useRoute, useRouter, withBase } from 'vitepress'
import { confetti } from './confetti.js'
import { data } from './content.data.js'
import { finished, sameLesson } from './lesson.js'
import { habit, hasStep, markStep, stepOf } from './habit.js'
import { useWords } from './words.js'
import Doel from './Doel.vue'
import KindIcon from './KindIcon.vue'

const props = defineProps({ end: Boolean })
const words = useWords()
const route = useRoute()
const router = useRouter()
const { site } = useData()
const ready = ref(false)
const found = ref(null)

const path = computed(() => route.path.replace(site.value.base, '/').replace(/\.html$/, ''))
const find = () => { found.value = ready.value ? stepOf(sameLesson(path.value)) : null }
const done = computed(() => found.value && hasStep(found.value.week, found.value.step))
const next = computed(() => {
  if (!found.value) return null
  const { week, i } = found.value
  return [...week.steps.slice(i + 1), ...week.steps.slice(0, i)].find((s) => !hasStep(week, s)) || null
})

// Reading in Bangla? Then the next lesson opens in Bangla too, if there is one.
const bangla = computed(() => path.value.includes('/bn/'))
const inMyLanguage = (href = '') => {
  const translated = href.replace('/basics/', '/basics/bn/')
  return bangla.value && data.checks[translated] ? translated : href
}
const nextName = computed(() => (next.value && data.checks[inMyLanguage(next.value.links[0]?.href)]?.from) || next.value?.name)

function finish() {
  const { week, step } = found.value
  const after = next.value
  if (!done.value) markStep(week, step)
  if (!after) confetti()
  const link = after && inMyLanguage(after.links[0]?.href)
  router.go(withBase(link || `/week/${week.n}`))
}

onMounted(() => { ready.value = true; find() })
watch(path, find)
</script>

<template>
  <p v-if="found && !end" class="step-bar">
    <KindIcon :kind="found.step.kind" :size="30" />
    <span><a :href="withBase(found.week.link)">{{ words.week(found.week.n) }}</a>{{ words.step(found.i + 1, found.week.steps.length) }} <span v-if="!bangla" class="step-bar-how" v-html="found.step.how" /></span>
  </p>
  <section v-else-if="found && finished" class="step-end" aria-label="Your plan">
    <Doel quiet :mood="done ? 'cheer' : 'happy'" :size="92" />
    <div>
      <p v-if="done"><strong>{{ words.did }}</strong></p>
      <p v-else-if="!bangla"><strong>Done when:</strong> <span v-html="found.step.done" /></p>
      <div class="step-actions">
        <button type="button" class="solid" @click="finish">{{ done ? '' : words.done }}{{ next ? `${words.next} ${nextName}` : done ? words.toWeek : words.last }}</button>
        <a :href="withBase(found.week.link)">{{ words.seeWeek(found.week.n) }}</a>
      </div>
    </div>
  </section>
</template>
