<script setup>
// Two searches, one joined list, and a reranker. The joined order is really calculated.
import { computed } from 'vue'
import Player from './Player.vue'

const DOCS = { refund: 'Refund time', return: 'How to return', e4012: 'Error E-4012', ship: 'Shipping cost', late: 'Late refunds', card: 'Card payments' }
const WORDS = ['refund', 'card', 'return', 'ship']
const MEANING = ['return', 'late', 'refund', 'e4012']
const score = {}
for (const list of [WORDS, MEANING]) list.forEach((d, i) => { score[d] = (score[d] || 0) + 1 / (61 + i) })
const JOINED = Object.keys(score).sort((a, b) => score[b] - score[a])
const BEST = ['late', 'refund', 'return', 'card', 'ship', 'e4012']

const steps = [
  { say: 'The question: “I sent it back three weeks ago. Where is my money?” It never says “refund”.', show: 'none' },
  { say: 'Search by words finds pages with the same words. The right page, “Late refunds”, isn’t there.', show: 'words' },
  { say: 'Search by meaning finds it in second place. But it also brings a page about an error code.', show: 'both' },
  { say: 'Their scores can’t be compared, so only the places count. Each page gets 1 / (60 + place) from each list.', show: 'joined' },
  { say: `Pages that both lists like go up. “Late refunds” is only number ${JOINED.indexOf('late') + 1}, because just one list had it.`, show: 'joined', mark: 'late' },
  { say: 'The reranker reads the question and each page together, like a person would. It is slow, so it gets only these few.', show: 'joined', reading: true },
  { say: 'It understands “three weeks ago” and “where”. “Late refunds” goes to the top.', show: 'best', mark: 'late' },
  { say: 'The top three go to the model. The rest stays out, because extra pages distract it and cost money.', show: 'best', mark: 'late', cut: true },
]
const place = computed(() => (show, side, doc) => {
  const list = { words: WORDS, both: side === 'a' ? WORDS : MEANING, joined: JOINED, best: BEST }[show]
  return list ? list.indexOf(doc) : -1
})
const split = (show) => show === 'words' || show === 'both'
const cards = Object.keys(DOCS).flatMap((d) => [{ d, side: 'a' }, { d, side: 'b' }])
function style(step, { d, side }) {
  const two = split(step.show)
  const i = side === 'b' && step.show === 'words' ? -1 : place.value(step.show, side, d)
  // When the lists join, both copies of a page move to the same place.
  return { '--row': Math.max(i, 0), '--col': two ? (side === 'a' ? 0 : 1) : 0.5, opacity: i < 0 || step.show === 'none' ? 0 : step.cut && i > 2 ? 0.25 : 1 }
}
</script>

<template>
  <Player v-slot="{ step }" :steps="steps">
    <div class="ranking">
      <p class="ranking-heads"><template v-if="split(step.show)"><span>By words</span><span>{{ step.show === 'both' ? 'By meaning' : '' }}</span></template><span v-else-if="step.show !== 'none'" class="one">{{ step.show === 'best' ? 'After reranking' : 'Joined' }}</span><span v-else class="one">“Where is my money?”</span></p>
      <div class="ranking-list">
        <div v-for="c in cards" :key="c.d + c.side" :style="style(step, c)" :class="{ mark: step.mark === c.d, reading: step.reading }"><b>{{ place(step.show, c.side, c.d) + 1 }}</b>{{ DOCS[c.d] }}</div>
      </div>
    </div>
  </Player>
</template>
