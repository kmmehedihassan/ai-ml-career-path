<script setup>
// Axes and scales for the demos. Draws at real pixel size, so text stays readable on phones.
import { computed, onBeforeUnmount, onMounted, ref } from 'vue'

const props = defineProps({
  x: Array, y: Array, xTicks: { type: Array, default: () => [] }, yTicks: { type: Array, default: () => [] },
  xLabel: String, yLabel: String, height: { type: Number, default: 270 }, label: String,
})
const box = ref(null)
const width = ref(640)
let watcher
onMounted(() => {
  watcher = new ResizeObserver(([e]) => { width.value = Math.max(260, e.contentRect.width) })
  watcher.observe(box.value)
})
onBeforeUnmount(() => watcher?.disconnect())

const left = computed(() => (props.yTicks.length || props.yLabel ? 44 : 8))
const bottom = computed(() => (props.xLabel ? 46 : props.xTicks.length ? 26 : 8))
const X = (v) => left.value + ((v - props.x[0]) / (props.x[1] - props.x[0])) * (width.value - left.value - 12)
const Y = (v) => 12 + (1 - (v - props.y[0]) / (props.y[1] - props.y[0])) * (props.height - 12 - bottom.value)
const line = (points) => points.map(([a, b], i) => `${i ? 'L' : 'M'}${X(a).toFixed(1)},${Y(b).toFixed(1)}`).join('')
const clip = `clip-${Math.random().toString(36).slice(2, 8)}`
</script>

<template>
  <div ref="box" class="plot">
    <ClientOnly>
      <svg :width="width" :height="height" role="img" :aria-label="label">
        <clipPath :id="clip"><rect :x="left" y="4" :width="width - left - 4" :height="height - bottom - 4" /></clipPath>
        <g class="plot-grid">
          <line v-for="t in yTicks" :key="t" :x1="left" :x2="width - 12" :y1="Y(t)" :y2="Y(t)" />
          <line :x1="left" :x2="width - 12" :y1="height - bottom" :y2="height - bottom" />
        </g>
        <g class="plot-text">
          <text v-for="t in yTicks" :key="t" :x="left - 8" :y="Y(t) + 4" text-anchor="end">{{ t }}</text>
          <text v-for="t in xTicks" :key="t" :x="X(t)" :y="height - bottom + 18" text-anchor="middle">{{ t }}</text>
          <text v-if="xLabel" :x="(left + width) / 2" :y="height - 6" text-anchor="middle">{{ xLabel }}</text>
          <text v-if="yLabel" :transform="`translate(12 ${(height - bottom) / 2}) rotate(-90)`" text-anchor="middle">{{ yLabel }}</text>
        </g>
        <g :clip-path="`url(#${clip})`"><slot :X="X" :Y="Y" :line="line" :width="width" /></g>
      </svg>
    </ClientOnly>
  </div>
</template>
