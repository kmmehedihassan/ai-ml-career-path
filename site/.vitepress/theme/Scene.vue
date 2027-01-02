<script setup>
// Six places on one day's walk: a village at dawn, an orchard, a river, a book market, the boat landing, the city at night.
defineProps({ n: Number })
const PALMS = [[90, 148, 1], [1010, 150, 1.100], [1120, 156, .8], [640, 150, .7]]
const TREES = [[70, 150, 1.100], [215, 158, .8], [390, 148, 1.050], [560, 158, .85], [735, 150, 1.100], [900, 158, .8], [1080, 148, 1.100]]
const FRUIT = [[-20, -62], [4, -50], [24, -66], [-4, -80], [14, -84]]
const BOATS = [[640, 104, .8, '#d6334a'], [850, 100, .65, '#ffe35a'], [1060, 116, 1.050, '#3059cf']]
const STALLS = [['#d6334a', 20], ['#3059cf', 220], ['#1b8a6b', 420], ['#c98500', 620], ['#d6334a', 820], ['#3059cf', 1020]]
const BOOKS = ['#3059cf', '#ffe35a', '#d6334a', '#1b8a6b', '#fff3b8', '#c98500', '#3059cf', '#d6334a', '#ffe35a']
const TOWERS = [[10, 80, 70], [95, 120, 60], [165, 70, 80], [255, 138, 64], [330, 92, 76], [415, 60, 60], [485, 110, 70], [565, 76, 84], [660, 132, 60], [730, 88, 74], [815, 116, 62], [885, 66, 86], [980, 142, 66], [1056, 84, 70], [1135, 104, 70]]
const STARS = [[60, 24], [180, 46], [330, 18], [470, 52], [610, 26], [770, 48], [860, 16], [1010, 40], [1130, 22], [250, 70], [700, 74]]
const lit = (a, b) => (a * 7 + b * 13 + a * b) % 5 < 2
</script>

<template>
  <svg class="scene" viewBox="0 0 1200 200" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
    <g v-if="n === 0">
      <rect width="1200" height="200" fill="#ffe1cd" /><rect y="80" width="1200" height="60" fill="#fff0dc" />
      <circle cx="860" cy="112" r="34" fill="#ff9d6b" />
      <path d="M0 128q150-40 320-8t340-6 300 4 240-10v92H0z" fill="#b9d8a0" />
      <path d="M0 152q200-26 430-8t420-4 350-2v62H0z" fill="#93c07a" />
      <g v-for="[x, y, s] in PALMS" :key="x" :transform="`translate(${x} ${y}) scale(${s})`">
        <path d="M0 0q-6-34 4-66" stroke="#7a5636" stroke-width="6" fill="none" />
        <path d="M4-66q-26-14-40 6 20-8 40-6zm0 0q26-14 40 6-20-8-40-6zm0 0q-12-26-34-22 20 6 34 22zm0 0q12-26 34-22-20 6-34 22z" fill="#3f8a52" />
      </g>
      <g transform="translate(300 104)"><rect x="6" y="18" width="74" height="34" fill="#e0b184" /><path d="M-4 20L43-8l47 28z" fill="#8795b0" /><rect x="34" y="28" width="16" height="24" fill="#7a5636" /></g>
      <g transform="translate(404 116)"><rect x="4" y="14" width="46" height="24" fill="#d8a273" /><path d="M-4 16L27-6l31 22z" fill="#a0693f" /></g>
    </g>
    <g v-else-if="n === 1">
      <rect width="1200" height="200" fill="#cfe9ff" />
      <path d="M150 50a18 18 0 0 1 34-8 16 16 0 0 1 26 12H150zM820 38a20 20 0 0 1 38-8 18 18 0 0 1 28 14h-66z" fill="#fff" />
      <path d="M0 138q300-30 620-8t580-10v80H0z" fill="#a9d48d" /><path d="M0 162q300-18 640-4t560-4v46H0z" fill="#86bb6c" />
      <g v-for="[x, y, s] in TREES" :key="x" :transform="`translate(${x} ${y}) scale(${s})`">
        <path d="M-6 0q4-24 0-44h14q-4 22 0 44z" fill="#7a5636" />
        <circle cx="-20" cy="-58" r="26" fill="#3f8a52" /><circle cx="22" cy="-60" r="28" fill="#47975c" /><circle cx="2" cy="-80" r="28" fill="#52a468" />
        <ellipse v-for="[a, b] in FRUIT" :key="a" :cx="a" :cy="b" rx="5" ry="6.500" fill="#ffc83d" />
      </g>
    </g>
    <g v-else-if="n === 2">
      <rect width="1200" height="200" fill="#b4e2ff" /><circle cx="930" cy="34" r="22" fill="#fff6c9" />
      <path d="M0 96q200-22 420-10t400-6 380 2v40H0z" fill="#9ccb8a" />
      <rect y="106" width="1200" height="94" fill="#7cc4ee" />
      <g v-for="[x, y, s, c] in BOATS" :key="x" :transform="`translate(${x} ${y}) scale(${s})`">
        <path d="M-52-6q52 30 104 0-8 22-52 22T-52-6z" fill="#7a5636" /><path d="M0 4v-64" stroke="#5f4228" stroke-width="4" /><path d="M4-58q46 20 2 50z" :fill="c" />
        <path d="M-34 0q12-20 28 0z" fill="#c99a62" />
      </g>
      <path d="M0 140q50-12 100 0t100 0 100 0 100 0 100 0 100 0 100 0 100 0 100 0 100 0 100 0 100 0v60H0z" fill="#56a9de" />
      <path d="M0 166q60-12 120 0t120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0v34H0z" fill="#3c8dc9" />
    </g>
    <g v-else-if="n === 3">
      <rect width="1200" height="200" fill="#ffe9b4" /><rect y="140" width="1200" height="60" fill="#d9bd92" />
      <path d="M0 34q100 30 200 0t200 0 200 0 200 0 200 0 200 0" fill="none" stroke="#8a6a44" stroke-width="2" />
      <circle v-for="i in 23" :key="i" :cx="i * 51" :cy="49 - Math.abs(((i * 51) % 200) - 100) * .14" r="5" fill="#ff9d6b" />
      <g v-for="[c, x] in STALLS" :key="x" :transform="`translate(${x} 62)`">
        <rect x="6" y="18" width="148" height="66" fill="#b98c5a" /><rect x="12" y="24" width="136" height="26" fill="#8a6239" /><rect x="12" y="54" width="136" height="26" fill="#8a6239" />
        <g v-for="row in 2" :key="row"><rect v-for="(b, i) in BOOKS" :key="i" :x="16 + i * 14.500" :y="row * 30 - 4 + (i * 5 + row) % 6" width="11" :height="24 - (i * 5 + row) % 6" :fill="BOOKS[(i + row * 4) % 9]" /></g>
        <path d="M-4 0h168l-10 22H6z" :fill="c" /><path v-for="i in 3" :key="i" :d="`M${i * 48 - 20} 0h24l-2 22h-22z`" fill="#fff" opacity=".85" />
      </g>
    </g>
    <g v-else-if="n === 4">
      <rect width="1200" height="200" fill="#ffb08f" /><rect width="1200" height="60" fill="#f79a98" /><circle cx="560" cy="112" r="46" fill="#ffe08a" />
      <path d="M0 104q160-18 340-6t300-4 560 4v20H0z" fill="#a86a7e" />
      <rect y="112" width="1200" height="88" fill="#d77f86" /><path d="M500 122h120M484 134h150M510 146h100" stroke="#ffe08a" stroke-width="4" stroke-linecap="round" />
      <g transform="translate(760 48)">
        <path d="M-10 62h300l-26 34H14z" fill="#23407f" /><rect x="14" y="36" width="246" height="28" fill="#fff" /><rect x="34" y="12" width="200" height="26" fill="#f2f6ff" /><rect x="84" y="-8" width="96" height="22" fill="#fff" />
        <rect v-for="i in 12" :key="i" :x="4 + i * 19" y="44" width="10" height="11" fill="#3059cf" /><rect v-for="i in 9" :key="`b${i}`" :x="26 + i * 20" y="19" width="10" height="11" fill="#3059cf" />
        <rect x="196" y="-14" width="18" height="28" fill="#d6334a" /><path d="M-2 62h284" stroke="#d6334a" stroke-width="5" />
      </g>
      <g transform="translate(150 112) scale(.8)"><path d="M-52-6q52 30 104 0-8 22-52 22T-52-6z" fill="#4a2f45" /><path d="M0 2v-26" stroke="#4a2f45" stroke-width="5" /><circle cy="-30" r="7" fill="#4a2f45" /></g>
      <path d="M0 158q60-10 120 0t120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0 120 0v42H0z" fill="#b9646f" />
    </g>
    <g v-else>
      <rect width="1200" height="200" fill="#1b2756" /><circle v-for="[x, y] in STARS" :key="x" :cx="x" :cy="y" r="2" fill="#fff6c9" />
      <circle cx="1060" cy="36" r="18" fill="#fff6c9" /><circle cx="1052" cy="31" r="15" fill="#1b2756" />
      <g v-for="([x, h, w], i) in TOWERS" :key="x">
        <rect :x="x" :y="176 - h" :width="w" :height="h" :fill="['#2c3b78', '#34468c', '#273467'][i % 3]" />
        <template v-for="r in Math.floor(h / 18)" :key="r"><rect v-for="c in Math.floor((w - 12) / 14)" :key="c" :x="x - 4 + c * 14" :y="176 - h - 8 + r * 18" width="7" height="9" :fill="lit(r + i, c) ? '#ffe35a' : '#1f2b5c'" /></template>
      </g>
      <rect y="170" width="1200" height="30" fill="#141d42" />
    </g>
  </svg>
</template>
