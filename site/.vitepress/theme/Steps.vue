<script setup>
// Walk through a program one line at a time and watch the variables change.
import { computed, ref, watch } from 'vue'

const props = defineProps({ steps: Array, text: String, tooLong: Boolean, failed: Boolean })
const emit = defineEmits(['line', 'last'])
const at = ref(0)
const now = computed(() => props.steps[at.value])
const letters = computed(() => Array.from(props.text))     // counts the way Python counts
const printed = computed(() => letters.value.slice(0, now.value.printed).join(''))
const last = computed(() => at.value === props.steps.length - 1)
const old = computed(() => {
  const seen = {}
  props.steps[at.value - 1]?.frames.forEach((f, depth) => f.variables.forEach(([n, v]) => { seen[`${depth}${f.name}${n}`] = v }))
  return seen
})
const isNew = (f, depth, [name, value]) => at.value > 0 && old.value[`${depth}${f.name}${name}`] !== value
const sentence = computed(() => {
  const s = now.value
  if (last.value && props.tooLong) return 'These are the first 400 steps. The program went on, so it was stopped here.'
  if (s.by) return `${s.by}() gives back ${s.gives}.`
  if (s.line) return `Line ${s.line} runs next.`
  return props.failed ? 'The program stopped here with an error.' : 'The program has finished.'
})
const go = (n) => { at.value = Math.min(Math.max(n, 0), props.steps.length - 1) }

watch(() => props.steps, () => { at.value = 0 })
watch(now, (s) => { emit('line', s.line); emit('last', last.value) }, { immediate: true })
</script>

<template>
  <div class="steps">
    <p class="steps-say" aria-live="polite">{{ sentence }}</p>
    <div class="steps-move">
      <button type="button" class="quiet" :disabled="at === 0" @click="go(at - 1)">Back</button>
      <button type="button" class="solid" :disabled="last" @click="go(at + 1)">Next</button>
      <label><span>Step {{ at + 1 }} of {{ steps.length }}</span><input v-model.number="at" type="range" min="0" :max="steps.length - 1"></label>
    </div>
    <div v-for="(f, depth) in now.frames" :key="depth" class="steps-frame" :class="{ inner: depth }">
      <p v-if="f.name"><strong>Inside {{ f.name }}()</strong></p>
      <dl v-if="f.variables.length">
        <div v-for="v in f.variables" :key="v[0]" :class="{ fresh: isNew(f, depth, v) }"><dt>{{ v[0] }}</dt><dd>{{ v[1] }}</dd></div>
      </dl>
      <p v-else class="sandbox-small">No variables yet.</p>
    </div>
    <div v-if="printed" class="screen" aria-label="Printed so far"><pre>{{ printed }}</pre></div>
  </div>
</template>
