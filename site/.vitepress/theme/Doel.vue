<script setup>
// Doel, the study bird. Poke him.
import { ref } from 'vue'
import { lines, pick } from './doel.js'

const props = defineProps({ mood: { type: String, default: 'happy' }, size: { type: Number, default: 120 }, quiet: Boolean, tie: Boolean, says: String })
const emit = defineEmits(['talk'])
const hop = ref(false)
let last = ''
function poke() {
  hop.value = false
  requestAnimationFrame(() => { hop.value = true })
  last = pick(lines, last)
  emit('talk', last)
}
</script>

<template>
  <component :is="quiet ? 'span' : 'button'" :type="quiet ? undefined : 'button'" :class="['doel', mood, { hop }]" :aria-label="quiet ? undefined : 'Poke Doel the study bird'" @click="!quiet && poke()" @animationend="hop = false">
    <svg viewBox="0 0 124 116" :width="size" :height="size * 116 / 124" aria-hidden="true">
      <g class="doel-legs"><path d="M56 96v13m-6 0h11M70 96v13m-6 0h11" /></g>
      <path class="doel-dark" d="M34 72C16 58 8 34 12 12l11-4c1 22 9 38 25 50z" />
      <path class="doel-light" d="M29 60C20 48 16 32 17 16l3-1c1 17 6 31 15 42z" />
      <ellipse class="doel-dark" cx="60" cy="72" rx="35" ry="28" />
      <path class="doel-light doel-belly" d="M92 62c5 18-6 35-27 35-15 0-23-8-24-16 12 6 38 4 51-19z" />
      <circle class="doel-dark" cx="76" cy="42" r="26" />
      <g class="doel-wing"><path class="doel-feather" d="M28 64c8-15 32-14 39 2-5 18-29 21-39-2z" /><path class="doel-light" d="M35 69c8 4 18 5 26 1-5 7-18 9-26-1z" /></g>
      <g v-if="tie" class="doel-tie"><path d="M84 63h9l2 5-4 4h-5l-4-4z" /><path d="M86 72h5l5 15-7 7-7-7z" /></g>
      <circle class="doel-cheek" cx="72" cy="52" r="5" />
      <g v-if="mood === 'sleep'" class="doel-line"><path d="M77 40c3 4 9 4 12 0" /></g>
      <g v-else-if="mood === 'cheer'" class="doel-line"><path d="M77 42c3-6 9-6 12 0" /></g>
      <g v-else class="doel-eye">
        <circle cx="83" cy="39" r="8" fill="#fff" />
        <circle :cx="85" :cy="mood === 'think' ? 35 : 40" r="4.600" fill="#141b33" />
        <circle :cx="87" :cy="mood === 'think' ? 33 : 38" r="1.500" fill="#fff" />
      </g>
      <path v-if="mood === 'cheer'" class="doel-beak" d="M100 38l17-3-9 9 7 8-16-5z" />
      <path v-else class="doel-beak" d="M100 38l17 7-17 6z" />
      <g class="doel-pencil"><path d="M52 20l30-8 2 6-30 9z" fill="#ffe35a" /><path d="M52 20l-8 6 10 1z" fill="#f2c9a0" /><path d="M82 12l5-1 2 6-5 1z" fill="#f07183" /></g>
      <g v-if="mood === 'sleep'" class="doel-z"><text x="98" y="26">z</text><text x="108" y="14">z</text></g>
    </svg>
  </component>
</template>
