<script setup>
// A short animation with one sentence for each step. Nothing moves until somebody presses Play.
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

const props = defineProps({ steps: Array })
const at = ref(0)
const playing = ref(false)
const started = ref(false)
const root = ref(null)
let timer, watcher

const last = computed(() => at.value === props.steps.length - 1)
// Long sentences stay longer.
const pause = () => Math.min(8000, Math.max(3200, 1500 + props.steps[at.value].say.split(/\s+/).length * 260))

function wait() {
  clearTimeout(timer)
  if (!playing.value) return
  if (last.value) { playing.value = false; return }
  timer = setTimeout(() => { at.value++; wait() }, pause())
}
function play() {
  if (playing.value) { playing.value = false; clearTimeout(timer); return }
  if (last.value) at.value = 0
  started.value = true
  playing.value = true
  wait()
}
function go(to) {
  started.value = true
  playing.value = false
  clearTimeout(timer)
  at.value = Math.min(props.steps.length - 1, Math.max(0, to))
}
onMounted(() => {
  // Don't play to an empty room.
  watcher = new IntersectionObserver(([e]) => { if (!e.isIntersecting && playing.value) play() })
  watcher.observe(root.value)
})
onBeforeUnmount(() => { clearTimeout(timer); watcher?.disconnect() })
</script>

<template>
  <div ref="root" class="movie" :class="{ playing }">
    <div class="movie-stage">
      <slot :at="at" :step="steps[at]" />
      <button v-if="!started" type="button" class="movie-start" @click="play"><svg viewBox="0 0 24 24" width="22" aria-hidden="true"><path d="M7 4.5v15l13-7.5z" fill="currentColor" /></svg>Play</button>
    </div>
    <!-- All sentences share one place, so the page doesn't jump. -->
    <div class="movie-say" :aria-live="playing ? 'off' : 'polite'">
      <p v-for="(s, i) in steps" :key="i" :class="{ now: i === at }" :aria-hidden="i !== at">{{ s.say }}</p>
    </div>
    <div class="movie-controls">
      <button type="button" class="quiet" :disabled="at === 0" @click="go(at - 1)">Back</button>
      <button type="button" class="solid" @click="play">{{ playing ? 'Pause' : last ? 'Again' : 'Play' }}</button>
      <button type="button" class="quiet" :disabled="last" @click="go(at + 1)">Next</button>
      <ol><li v-for="(s, i) in steps" :key="i"><button type="button" :class="{ past: i <= at }" :aria-label="`Step ${i + 1} of ${steps.length}`" :aria-current="i === at ? 'step' : undefined" @click="go(i)" /></li></ol>
    </div>
  </div>
</template>
