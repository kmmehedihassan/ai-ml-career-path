<script setup>
import { computed, ref } from 'vue'
import Plot from './Plot.vue'

const degree = ref(1)
// Noisy points around one wave. Fixed, so everybody sees the same picture.
const noise = [0.18, -0.22, 0.31, -0.05, -0.28, 0.24, 0.12, -0.3, 0.2, -0.14, 0.27, -0.2, 0.08, -0.25]
const noise2 = [-0.16, 0.25, -0.08, 0.3, -0.24, 0.05, -0.29, 0.21, 0.15, -0.26, 0.1, 0.28, -0.18]
const wave = (x) => Math.sin(Math.PI * x)
const train = noise.map((e, i) => { const x = -1 + (2 * i) / 13; return [x, wave(x) + e] })
const fresh = noise2.map((e, i) => { const x = -0.92 + (1.84 * i) / 12; return [x, wave(x) + e] })

// Least squares with a well-behaved basis (Chebyshev polynomials).
const basis = (x, d) => Array.from({ length: d + 1 }, (_, k) => Math.cos(k * Math.acos(Math.max(-1, Math.min(1, x)))))
function fit(d) {
  const A = Array.from({ length: d + 1 }, () => Array(d + 2).fill(0))
  for (const [x, y] of train) {
    const b = basis(x, d)
    b.forEach((u, i) => { b.forEach((v, j) => { A[i][j] += u * v }); A[i][d + 1] += u * y })
  }
  for (let i = 0; i <= d; i++) {
    let p = i
    for (let r = i; r <= d; r++) if (Math.abs(A[r][i]) > Math.abs(A[p][i])) p = r
    ;[A[i], A[p]] = [A[p], A[i]]
    for (let r = 0; r <= d; r++) {
      if (r === i) continue
      const f = A[r][i] / A[i][i]
      for (let c = i; c <= d + 1; c++) A[r][c] -= f * A[i][c]
    }
  }
  const w = A.map((row, i) => row[d + 1] / row[i])
  return (x) => basis(x, d).reduce((s, b, i) => s + b * w[i], 0)
}
const model = computed(() => fit(degree.value))
const error = (points) => Math.sqrt(points.reduce((s, [x, y]) => s + (model.value(x) - y) ** 2, 0) / points.length)
const curve = computed(() => Array.from({ length: 241 }, (_, i) => -1 + i / 120).map((x) => [x, model.value(x)]))
const verdict = computed(() => degree.value < 3 ? 'Too simple. It misses the shape, so both errors are high.'
  : degree.value < 10 ? 'About right. It follows the wave and ignores the noise.'
    : 'Overfitting. It chases each blue point, and gets worse on new ones.')
</script>

<template>
  <div class="controls">
    <label>Flexibility of the curve <output>{{ degree }}</output>
      <input v-model.number="degree" type="range" min="1" max="13" step="1"></label>
  </div>
  <Plot :x="[-1.05, 1.05]" :y="[-2, 2]" label="Points from a noisy wave and the curve fitted to them">
    <template #default="{ X, Y, line }">
      <path :d="line(curve)" class="s-text" />
      <rect v-for="([x, y], i) in fresh" :key="`f${i}`" :x="X(x) - 5" :y="Y(y) - 5" width="10" height="10" class="hollow-red" />
      <circle v-for="([x, y], i) in train" :key="i" :cx="X(x)" :cy="Y(y)" r="6" class="f-blue" />
    </template>
  </Plot>
  <div class="meters">
    <div><span><i class="key blue" />Error on the points it studied</span><meter min="0" max="1" :value="error(train)" /><b>{{ error(train).toFixed(2) }}</b></div>
    <div><span><i class="key red" />Error on new points</span><meter class="red" min="0" max="1" :value="Math.min(1, error(fresh))" /><b>{{ error(fresh).toFixed(2) }}</b></div>
  </div>
  <p class="verdict" aria-live="polite">{{ verdict }}</p>
</template>
