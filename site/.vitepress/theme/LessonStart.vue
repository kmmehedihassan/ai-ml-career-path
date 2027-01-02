<script setup>
// Where you are in this lesson, and the choice between small parts and the whole page.
import { nextTick, onBeforeUnmount, onMounted, ref } from 'vue'
import { useData, useRoute } from 'vitepress'
import { lesson, leaveLesson, openPart, setWhole, startLesson } from './lesson.js'
import { useWords } from './words.js'

const props = defineProps({ titles: String })
const titles = JSON.parse(decodeURIComponent(props.titles))
const route = useRoute()
const { site } = useData()
const words = useWords()
const path = route.path.replace(site.value.base, '/').replace(/\.html$/, '')
const ready = ref(false)
const back = ref(0)       // the part where somebody stopped last time

const section = (n) => document.getElementById(`part-${n}`)
async function go(n) {
  openPart(n, { remember: false })
  back.value = 0
  await nextTick()
  section(n)?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
}
// A link to a heading must work, also when that part is still closed.
async function followHash() {
  const target = location.hash.length > 1 ? document.getElementById(decodeURIComponent(location.hash.slice(1))) : null
  const part = target?.closest('.part')
  if (!part || lesson.whole || +part.dataset.n <= lesson.open) return
  openPart(+part.dataset.n, { remember: false })
  await nextTick()
  target.scrollIntoView()
}
onMounted(() => {
  startLesson(path, titles)
  ready.value = true
  if (!lesson.whole && lesson.before > 1 && lesson.before < titles.length && !location.hash) back.value = lesson.before
  followHash()
  addEventListener('hashchange', followHash)
})
onBeforeUnmount(() => { removeEventListener('hashchange', followHash); leaveLesson(path) })
</script>

<template>
  <nav v-if="ready" class="lesson-start" :aria-label="words.part(lesson.open, titles.length)">
    <ol v-if="!lesson.whole">
      <li v-for="(t, i) in titles" :key="i"><button type="button" :class="{ open: i < lesson.open }" :title="t" :aria-label="`${words.part(i + 1, titles.length)}: ${t}`" @click="go(i + 1)" /></li>
    </ol>
    <p>
      <template v-if="back">{{ words.stopped(back) }} <button type="button" class="linkish" @click="go(back)">{{ words.goThere }}</button></template>
      <span v-else-if="!lesson.whole">{{ words.part(lesson.open, titles.length) }}</span>
      <button type="button" class="linkish" @click="setWhole(!lesson.whole)">{{ lesson.whole ? words.parts : words.whole }}</button>
    </p>
  </nav>
</template>
