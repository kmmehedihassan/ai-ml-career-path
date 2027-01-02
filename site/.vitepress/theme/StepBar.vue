<script setup>
// On a lesson or an exercise: which step of your plan is this, and what comes after it?
import { computed, onMounted, ref, watch } from 'vue'
import { useData, useRoute, useRouter, withBase } from 'vitepress'
import { confetti } from './confetti.js'
import { habit, hasStep, markStep, stepOf } from './habit.js'
import Doel from './Doel.vue'
import KindIcon from './KindIcon.vue'

const props = defineProps({ end: Boolean })
const route = useRoute()
const router = useRouter()
const { site } = useData()
const ready = ref(false)
const found = ref(null)

const path = computed(() => route.path.replace(site.value.base, '/').replace(/\.html$/, ''))
const find = () => { found.value = ready.value ? stepOf(path.value) : null }
const done = computed(() => found.value && hasStep(found.value.week, found.value.step))
const next = computed(() => {
  if (!found.value) return null
  const { week, i } = found.value
  return [...week.steps.slice(i + 1), ...week.steps.slice(0, i)].find((s) => !hasStep(week, s)) || null
})

function finish() {
  const { week, step } = found.value
  const after = next.value
  if (!done.value) markStep(week, step)
  if (!after) confetti()
  const link = after?.links[0]?.href
  router.go(withBase(link || `/week/${week.n}`))
}

onMounted(() => { ready.value = true; find() })
watch(path, find)
</script>

<template>
  <p v-if="found && !end" class="step-bar">
    <KindIcon :kind="found.step.kind" :size="30" />
    <span><a :href="withBase(found.week.link)">Week {{ found.week.n }}</a>, step {{ found.i + 1 }} of {{ found.week.steps.length }}. <span class="step-bar-how" v-html="found.step.how" /></span>
  </p>
  <section v-else-if="found" class="step-end" aria-label="Your plan">
    <Doel quiet :mood="done ? 'cheer' : 'happy'" :size="92" />
    <div>
      <p v-if="done"><strong>You have done this step.</strong></p>
      <p v-else><strong>Done when:</strong> <span v-html="found.step.done" /></p>
      <div class="step-actions">
        <button type="button" class="solid" @click="finish">{{ done ? '' : 'Done. ' }}{{ next ? `Next: ${next.name}` : done ? 'Back to the week' : 'That was the last step!' }}</button>
        <a :href="withBase(found.week.link)">See week {{ found.week.n }}</a>
      </div>
    </div>
  </section>
</template>
