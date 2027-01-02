<script setup>
import { computed, nextTick, onMounted, ref, watchEffect } from 'vue'
import { lesson, openPart } from './lesson.js'
import { useWords } from './words.js'

const props = defineProps({ n: Number })
const words = useWords()
const root = ref(null)
const closed = computed(() => !lesson.whole && lesson.path && props.n > lesson.open)
const last = computed(() => !lesson.whole && lesson.path && props.n === lesson.open && props.n < lesson.titles.length)

async function goOn() {
  const next = props.n + 1
  openPart(next)
  await nextTick()
  const part = document.getElementById(`part-${next}`)
  part.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
  const heading = part.querySelector('h2')
  heading.tabIndex = -1
  heading.focus({ preventScroll: true })
}
onMounted(() => {
  // "until-found": searching the page still finds words in a closed part, and opens it.
  watchEffect(() => (closed.value ? root.value.setAttribute('hidden', 'until-found') : root.value.removeAttribute('hidden')), { flush: 'post' })
  root.value.addEventListener('beforematch', () => openPart(props.n, { remember: false }))
})
</script>

<template>
  <section :id="`part-${n}`" ref="root" class="part" :data-n="n">
    <slot />
    <p v-if="last" class="go-on">
      <button type="button" class="solid" @click="goOn"><small>{{ words.goOn }}</small> {{ lesson.titles[n] }}</button>
      <span>{{ words.part(n, lesson.titles.length) }}</span>
    </p>
  </section>
</template>
