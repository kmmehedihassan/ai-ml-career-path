<script setup>
// An LLM writes one token at a time. The chances are invented to show the idea.
import Player from './Player.vue'

const START = ['The', 'capital', 'of', 'Bangladesh', 'is']
const steps = [
  { say: 'You give the model these words. They are cut into tokens, small pieces of text.', added: [] },
  { say: 'It doesn’t think of a whole answer. It gives every possible next token a score. Here are the top three.', added: [], top: [['Dhaka', 92], ['a', 4], ['the', 2]] },
  { say: 'One is chosen and added to the text. Then everything starts again, with one more token.', added: ['Dhaka'] },
  { say: 'What could come next? Now several choices are good, so the temperature matters.', added: ['Dhaka'], top: [['.', 48], [',', 34], ['and', 9]] },
  { say: 'It chose the comma, so it has to go on. A token can’t be taken back.', added: ['Dhaka', ','], top: [['a', 51], ['which', 17], ['home', 12]] },
  { say: 'Token by token, the sentence grows. For an answer of 300 tokens, this happens 300 times. That is why you see it appear word by word.', added: ['Dhaka', ',', 'a', 'city', 'on', 'the', 'Buriganga', '.'] },
  { say: 'Notice what never happened: nobody looked anything up, and nobody checked if it is true.', added: ['Dhaka', ',', 'a', 'city', 'on', 'the', 'Buriganga', '.'] },
  { say: 'Ask about something rare, and it works in exactly the same way. Three weak guesses, and one of them will be written with full confidence.', start: ['The', 'mayor', 'of', 'Xyloville', 'in', '1987', 'was'], added: [], top: [['John', 9], ['Robert', 7], ['a', 6]] },
]
</script>

<template>
  <Player v-slot="{ step }" :steps="steps">
    <div class="writing">
      <p class="writing-text"><span v-for="(w, i) in [...(step.start || START), ...step.added]" :key="(step.start ? 'x' : '') + i + w" :class="{ new: i >= (step.start || START).length }">{{ w }}</span><i aria-hidden="true" /></p>
      <ul>
        <li v-for="i in 3" :key="i" :class="{ off: !step.top }"><b>{{ step.top?.[i - 1][0] || ' ' }}</b><span><i :style="{ width: `${step.top?.[i - 1][1] || 0}%` }" /></span><em>{{ step.top ? `${step.top[i - 1][1]}%` : '' }}</em></li>
      </ul>
    </div>
  </Player>
</template>
