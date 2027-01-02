<script setup>
// The context window of an agent fills up, and is cleaned in two ways. All sizes in thousands of tokens.
import Player from './Player.vue'

const SIZE = 100
const KINDS = { rules: 'Rules', tools: 'Tool descriptions', talk: 'Conversation', results: 'Tool results', note: 'Summary', room: 'Free' }
const steps = [
  { say: 'This is everything the model can see: its desk. It starts with the rules and the list of tools.', has: { rules: 4, tools: 10 } },
  { say: 'You ask something, and the agent looks for files. Every result lands on the desk and stays there.', has: { rules: 4, tools: 10, talk: 4, results: 18 } },
  { say: 'After ten steps most of the desk is old results. And all of it is sent, read and paid for again at every step.', has: { rules: 4, tools: 10, talk: 12, results: 48 } },
  { say: 'The desk is nearly full. Long before the limit, the model starts to miss things, like you do on a messy desk.', has: { rules: 4, tools: 10, talk: 18, results: 62 }, bad: true },
  { say: 'First cleaning: throw away old tool results. If the agent needs a file again, it can open it again.', has: { rules: 4, tools: 10, talk: 18, results: 12 } },
  { say: 'Work goes on, and the conversation grows too.', has: { rules: 4, tools: 10, talk: 46, results: 26 } },
  { say: 'Second cleaning: write a summary, and start with a clean desk. It keeps the goal, the decisions, the names and the open questions.', has: { rules: 4, tools: 10, note: 5, talk: 3, results: 4 } },
  { say: 'What isn’t in the summary is gone. So important facts belong in a file or a database, and not only on the desk.', has: { rules: 4, tools: 10, note: 5, talk: 3, results: 4 } },
]
const used = (has) => Object.values(has).reduce((a, b) => a + b, 0)
</script>

<template>
  <Player v-slot="{ step }" :steps="steps">
    <div class="window" :class="{ bad: step.bad }">
      <div class="window-desk"><i v-for="(label, k) in KINDS" :key="k" :class="`k-${k}`" :style="{ flexGrow: k === 'room' ? SIZE - used(step.has) : step.has[k] || 0 }"><span v-if="k === 'room' ? SIZE - used(step.has) > 11 : (step.has[k] || 0) > 11">{{ label }}</span></i></div>
      <ul><li v-for="(label, k) in KINDS" v-show="k !== 'room'" :key="k" :class="{ off: !step.has[k] }"><i :class="`k-${k}`" />{{ label }}<b>{{ step.has[k] ? `${step.has[k]}k` : '' }}</b></li></ul>
      <p><strong>{{ used(step.has) }}%</strong> of the desk is used</p>
    </div>
  </Player>
</template>
