<script setup>
// A mango tree: one leaf for each practice day, one mango for each finished week.
import { computed, onMounted, ref } from 'vue'

const props = defineProps({ days: { type: Number, default: 0 }, weeks: { type: Number, default: 0 }, solved: { type: Number, default: 0 } })
const night = ref(false)
onMounted(() => { const h = new Date().getHours(); night.value = h >= 18 || h < 6 })

const GROUND = 250
const height = computed(() => Math.min(118, 16 + props.days * 5))
const top = computed(() => GROUND - height.value)
const shown = computed(() => Math.min(props.days, 150))
// Sunflower spacing fills the crown evenly, however many leaves there are.
const spot = (i, step) => { const a = i * 2.39996, r = step * Math.sqrt(i + 0.3); return [180 + r * Math.cos(a), r * Math.sin(a) * 0.72, a] }
const step = computed(() => Math.min(13, 92 / Math.sqrt(Math.max(1, shown.value))))
const leaves = computed(() => Array.from({ length: shown.value }, (_, i) => {
  const [x, y, a] = spot(i, step.value)
  return { x, y: top.value + y - Math.min(20, shown.value), turn: (a * 180) / Math.PI, shade: i % 3 }
}))
const mangoes = computed(() => Array.from({ length: Math.min(props.weeks, 36) }, (_, i) => {
  // Spread the fruit over the whole crown.
  const crown = Math.max(20, step.value * Math.sqrt(shown.value))
  const [x, y] = spot(i + 1, (crown * 0.82) / Math.sqrt(Math.min(props.weeks, 36) + 1))
  return { x, y: top.value + y * 0.9 - 6 }
}))
const next = computed(() => [[7, `A nest appears after 7 practice days. ${7 - props.days} to go.`],
  [21, `Flowers open after 21 practice days. ${21 - props.days} to go.`], [66, `Lanterns light up after 66 practice days. ${66 - props.days} to go.`]].find(([n]) => props.days < n)?.[1]
  || (props.solved ? 'Your tree has everything. Now it just gets bigger.' : ''))
const plural = (n, one, many) => `${n} ${n === 1 ? one : many}`
</script>

<template>
  <figure class="tree">
    <svg viewBox="0 0 360 290" role="img" :aria-label="`Your mango tree: ${plural(days, 'leaf', 'leaves')} and ${plural(weeks, 'mango', 'mangoes')}`">
      <rect width="360" height="290" rx="6" :class="night ? 'sky-night' : 'sky-day'" />
      <template v-if="night"><circle cx="302" cy="52" r="20" fill="#fff3b8" /><circle cx="311" cy="46" r="17" class="sky-night" /><circle v-for="[x, y] in [[40, 40], [92, 74], [140, 30], [226, 44], [250, 90], [62, 112]]" :key="x" :cx="x" :cy="y" r="1.800" fill="#fff" /></template>
      <template v-else><circle cx="302" cy="52" r="22" fill="#ffd84a" /><path transform="translate(176 46)" d="M36 66q10-16 26-6 14-12 24 4 14-2 12 10H34q-8-4 2-8z" fill="#fff" /></template>
      <path d="M0 250q90-16 180-4t180-2v46H0z" fill="#7dbb6a" /><path d="M0 268q120-10 360 0v22H0z" fill="#5fa352" />
      <g v-if="solved" transform="translate(-36 26)"><g class="kite"><path d="M64 96l20-26 18 24-22 24z" fill="#d6334a" /><path d="M84 70l-4 48M64 96l38-2" stroke="#fff" stroke-width="1.500" /><path d="M80 118q-10 20 6 32t-2 34" fill="none" stroke="#fff" stroke-width="1.500" /></g></g>
      <template v-if="!days"><ellipse cx="180" cy="252" rx="26" ry="8" fill="#8a5a34" /><ellipse cx="180" cy="247" rx="7" ry="4.500" fill="#d9a066" /></template>
      <template v-else>
        <path :d="`M${180 - 3 - Math.min(days, 60) * 0.13},${GROUND + 2}Q178,${GROUND - height / 2} 179,${top}L181,${top}Q183,${GROUND - height / 2} ${180 + 3 + Math.min(days, 60) * 0.13},${GROUND + 2}z`" fill="#8a5a34" />
        <path v-if="days >= 12" :d="`M180,${top + 40}Q160,${top + 20} 138,${top + 8}M180,${top + 32}Q204,${top + 16} 222,${top + 6}`" fill="none" stroke="#8a5a34" stroke-width="5" stroke-linecap="round" />
        <g class="crown">
          <ellipse v-for="(l, i) in leaves" :key="i" :cx="l.x" :cy="l.y" rx="14" ry="7" :transform="`rotate(${l.turn} ${l.x} ${l.y})`" :class="`leaf-${l.shade}`" />
          <template v-if="days >= 21"><g v-for="i in 7" :key="`f${i}`" :transform="`translate(${leaves[(i * 5) % leaves.length].x} ${leaves[(i * 5) % leaves.length].y})`"><circle r="5" fill="#fff6d6" /><circle r="2" fill="#f2a024" /></g></template>
          <g v-for="(m, i) in mangoes" :key="`m${i}`" :transform="`translate(${m.x} ${m.y})`"><path d="M0-9q9 0 9 10t-9 10q-10-1-9-11 1-9 9-9z" fill="#f2a024" /><path d="M-5 0q0-5 4-6" fill="none" stroke="#ffd98a" stroke-width="2" stroke-linecap="round" /></g>
          <g v-if="days >= 66"><g v-for="[x, d] in [[130, 20], [180, 34], [232, 18]]" :key="x" :transform="`translate(${x} ${top + d})`"><path d="M0-16v9" stroke="#51597a" /><rect x="-6" y="-7" width="12" height="15" rx="4" fill="#ffe35a" /></g></g>
        </g>
        <g v-if="days >= 7" :transform="`translate(${days >= 12 ? 222 : 184} ${top + (days >= 12 ? 4 : 2)})`"><path d="M-15-4h30q-2 13-15 13t-15-13z" fill="#a87442" /><path d="M-13 0h26M-10 4h20" stroke="#6f4723" stroke-width="1.500" /><circle cx="-4" cy="-6" r="4.500" fill="#e9f0ff" /><circle cx="5" cy="-6" r="4.500" fill="#dbe6ff" /></g>
      </template>
    </svg>
    <figcaption v-if="!days">Your mango tree is still a seed. It sprouts on your first practice day, and it never loses a leaf.</figcaption>
    <figcaption v-else><strong>{{ plural(days, 'leaf', 'leaves') }}</strong> for practice days, <strong>{{ plural(weeks, 'mango', 'mangoes') }}</strong> for finished weeks. {{ next }}<template v-if="!solved && days"> Solve a coding exercise to fly a kite.</template> It never loses a leaf.</figcaption>
  </figure>
</template>
