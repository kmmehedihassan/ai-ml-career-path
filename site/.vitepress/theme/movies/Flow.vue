<script setup>
// Boxes, lines and a message that travels between them. The stories are in flows.js.
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'
import Player from './Player.vue'
import { flows } from './flows.js'

const props = defineProps({ name: String })
const flow = flows[props.name]
const narrow = ref(false)
let query
const change = () => { narrow.value = query.matches }
onMounted(() => { query = matchMedia('(max-width: 640px)'); change(); query.addEventListener('change', change) })
onBeforeUnmount(() => query?.removeEventListener('change', change))

const size = computed(() => (narrow.value ? flow.small : flow.wide))
const W = computed(() => (narrow.value ? 104 : 156))
const H = 62
const place = (id) => { const [x, y] = flow.boxes[id][narrow.value ? 'small' : 'at']; return { x, y } }
// What each box shows at this step: the newest text that an earlier step gave it.
const shown = (at, id) => flow.steps.slice(0, at + 1).reduce((text, s) => s.set?.[id] ?? text, '')
const tone = (at, id) => flow.steps.slice(0, at + 1).reduce((t, s) => s.tone?.[id] ?? t, '')
const width = (text) => text.length * (narrow.value ? 7.1 : 8) + 22
</script>

<template>
  <Player v-slot="{ at, step }" :steps="flow.steps">
    <svg class="flow" :viewBox="`0 0 ${size[0]} ${size[1]}`" role="img" :aria-label="flow.about">
      <line v-for="[a, b] in flow.lines" :key="a + b" :x1="place(a).x" :y1="place(a).y" :x2="place(b).x" :y2="place(b).y" class="flow-line" :class="{ on: step.go && step.go.includes(a) && step.go.includes(b) }" />
      <g v-for="(box, id) in flow.boxes" :key="id" :transform="`translate(${place(id).x} ${place(id).y})`" class="flow-box" :class="[tone(at, id), { on: step.on?.includes(id) || step.go?.[1] === id }]">
        <rect :x="-W / 2" :y="-H / 2" :width="W" :height="H" rx="12" />
        <text :y="shown(at, id) ? -7 : 6" class="flow-name">{{ narrow ? box.short || box.name : box.name }}</text>
        <text v-if="shown(at, id)" y="16" class="flow-text">{{ shown(at, id) }}</text>
      </g>
      <g v-if="step.go" :key="at" class="flow-pack" :class="step.bad && 'bad'" :style="{ '--x0': `${place(step.go[0]).x}px`, '--y0': `${place(step.go[0]).y}px`, '--x1': `${(place(step.go[0]).x + place(step.go[1]).x) / 2}px`, '--y1': `${(place(step.go[0]).y + place(step.go[1]).y) / 2}px` }">
        <rect :x="-width(step.pack) / 2" y="-15" :width="width(step.pack)" height="30" rx="15" />
        <text y="5">{{ step.pack }}</text>
      </g>
    </svg>
  </Player>
</template>
