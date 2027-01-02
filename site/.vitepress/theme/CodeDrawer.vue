<script setup>
// The sandbox beside any page. "Try it" under a code block opens it with that code.
import { computed, nextTick, onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { defineClientComponent, useRoute, withBase } from 'vitepress'
import { fromPage, request } from './sandbox.js'

const Sandbox = defineClientComponent(() => import('./Sandbox.vue'))
const route = useRoute()
const ready = ref(false)
const open = ref(false)
const close = ref(null)
let opener

const quiet = computed(() => /\/(predict|mock|offline|ai-ml-career-path\/|week\/\d+)$/.test(route.path))   // opens when asked, but shows no button
const offered = computed(() => !/\/(sandbox|today)$/.test(route.path))

function show() {
  open.value = true
  nextTick(() => close.value?.focus({ preventScroll: true }))
}
function hide() {
  open.value = false
  nextTick(() => (opener?.isConnected ? opener : document.querySelector('.code-open'))?.focus({ preventScroll: true }))
}
function click(event) {
  const button = event.target.closest?.('.try-code')
  if (!button) return
  opener = button
  request.value = fromPage(button)
}
function key(event) {
  if (event.key === 'Escape' && open.value && !event.target.closest?.('.cm-editor')) hide()
}

// Any page can ask for the sandbox by handing it some code.
watch(request, (next) => { if (next && offered.value && !open.value) show() })
watch([open, offered], () => {
  if (!offered.value) open.value = false
  document.documentElement.classList.toggle('code-on', open.value)
})
onMounted(() => {
  ready.value = true
  document.addEventListener('click', click)
  document.addEventListener('keydown', key)
})
onBeforeUnmount(() => {
  document.removeEventListener('click', click)
  document.removeEventListener('keydown', key)
})
</script>

<template>
  <template v-if="ready && offered">
    <button v-if="!open && !quiet" type="button" class="code-open" @click="show">Code</button>
    <aside v-if="open" class="code-drawer" aria-label="Sandbox">
      <div class="code-head">
        <strong>Sandbox</strong>
        <a :href="withBase('/sandbox')">Full page</a>
        <button ref="close" type="button" class="quiet" @click="hide">Close</button>
      </div>
      <Sandbox beside />
    </aside>
  </template>
</template>
