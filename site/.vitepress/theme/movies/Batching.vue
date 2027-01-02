<script setup>
// Eight answers of different length on a server with three places. Both plans are really calculated.
import Player from './Player.vue'

const LENGTH = [3, 8, 2, 6, 4, 2, 5, 3]
const PLACES = 3
function bus() {       // wait for everybody, then load the next group
  let time = 0
  const out = []
  for (let i = 0; i < LENGTH.length; i += PLACES) {
    const group = LENGTH.slice(i, i + PLACES)
    group.forEach((l, place) => out.push({ id: i + place, place, from: time, to: time + l }))
    time += Math.max(...group)
  }
  return out
}
function lift() {      // a free place is taken at once
  const free = Array(PLACES).fill(0)
  return LENGTH.map((l, id) => {
    const place = free.indexOf(Math.min(...free))
    const from = free[place]
    free[place] += l
    return { id, place, from, to: from + l }
  })
}
const plans = [['A bus: wait for everybody', bus()], ['A ski lift: take the next free place', lift()]]
const end = plans.map(([, p]) => Math.max(...p.map((x) => x.to)))
const ALL = Math.max(...end)
const busy = end.map((e) => Math.round((LENGTH.reduce((a, b) => a + b) / (e * PLACES)) * 100))
const steps = [
  { say: 'Eight people ask at the same time. The graphics card can write three answers at once. Each box is one answer, and longer boxes are longer answers.', time: [0, 0] },
  { say: 'The simple plan is a bus. Three answers start together.', time: [3, 0] },
  { say: 'Two of them are finished early, but the bus waits for the longest one. The empty places cost money and do nothing.', time: [8, 0] },
  { say: `The next group starts only now. In the end it takes ${end[0]} steps, and the card was busy ${busy[0]}% of the time.`, time: [end[0], 0] },
  { say: 'The other plan is a ski lift. As soon as one place is free, the next person sits down.', time: [end[0], 5] },
  { say: `No waiting: ${end[1]} steps instead of ${end[0]}, and ${busy[1]}% busy, with the same card.`, time: [end[0], end[1]] },
  { say: 'This is called continuous batching. Servers such as vLLM do it for you, and it is one reason not to write your own.', time: [end[0], end[1]] },
]
</script>

<template>
  <Player v-slot="{ step }" :steps="steps">
    <div class="batching">
      <div v-for="([name, plan], p) in plans" :key="name">
        <p>{{ name }}<b v-if="step.time[p] >= end[p]">{{ end[p] }} steps</b></p>
        <div class="batching-plan">
          <i v-for="x in plan" :key="x.id" v-show="step.time[p] > x.from" :class="`c${x.id % 4}`" :style="{ top: `${x.place * 30 + 3}px`, left: `${(x.from / ALL) * 100}%`, width: `${(Math.max(0, Math.min(x.to, step.time[p]) - x.from) / ALL) * 100}%` }"><span v-if="step.time[p] >= x.to">{{ x.id + 1 }}</span></i>
        </div>
      </div>
    </div>
  </Player>
</template>
