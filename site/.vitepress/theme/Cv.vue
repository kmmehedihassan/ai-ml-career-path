<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import patterns from '../../../market/skills.json'
import market from '../../../market/results.json'
import { SKILLS, checkLine, chooseWorks, mostAsked, readPost, workLink } from './cv.js'
import { read, write } from './store.js'
import Doel from './Doel.vue'

const ROLES = { ai: 'AI engineer', ml: 'ML engineer' }
const LEVELS = ['Not yet', 'I learned it', 'I can show it']
const EXAMPLES = [
  'Worked on various AI projects using Python',
  'Built a chatbot for a clinic using RAG',
  'Built an assistant over 400 pages of university rules; splitting by heading raised correct answers from 58% to 81% on 50 test questions.',
]
const ready = ref(false)
const role = ref('ai')
const levels = ref({})
const line = ref('')
const post = ref('')
const cv = ref('')
let example = 0

const shares = computed(() => market[role.value].skills)
const names = computed(() => mostAsked(shares.value))
const works = computed(() => chooseWorks(shares.value, names.value, levels.value))
const shown = computed(() => names.value.filter((n) => levels.value[n] === 2))
const added = computed(() => names.value.filter((n) => works.value.some((w) => w.adds.includes(n))))
const open = computed(() => names.value.filter((n) => !shown.value.includes(n) && !added.value.includes(n)))
const checks = computed(() => checkLine(line.value))
const wrong = computed(() => checks.value.filter((c) => !c.ok))
const result = computed(() => (post.value.trim().length > 80 ? readPost(post.value, cv.value, patterns, levels.value) : null))
const GROUPS = {
  say: ['You can show it, but your CV doesn\'t say it', 'The quickest repair there is. Add it today, in the words of the post.'],
  missing: ['Missing', 'Not everything here is a must. Read the post again: what stands first, and what is only "nice to have"?'],
  prove: ['You learned it. Now show it', 'One small finished thing is enough to say "I did this".'],
  ready: ['You have it', 'Be ready to talk about each one for two minutes.'],
}

function save() {
  write('cv', { role: role.value, levels: levels.value })
}
function rate(name, level) {
  levels.value = { ...levels.value, [name]: level }
  save()
}
function tryExample() {
  line.value = EXAMPLES[example]
  example = (example + 1) % EXAMPLES.length
}

onMounted(() => {
  const saved = read('cv', null)
  if (saved) { role.value = saved.role; levels.value = saved.levels }
  ready.value = true
})
</script>

<template>
  <div class="cv">
    <h2 id="your-next-three-works">1. Your next three works</h2>
    <p>For each one: could you open a link right now and say "I built this"?</p>
    <form class="finder cv-role" aria-label="The job you want" @change="save" @submit.prevent>
      <fieldset :disabled="!ready">
        <legend>Which job do you want?</legend>
        <label v-for="(name, id) in ROLES" :key="id"><input v-model="role" type="radio" name="cv-role" :value="id"><span>{{ name }}</span></label>
      </fieldset>
      <p class="cv-from">These {{ names.length }} are what {{ market[role].jobs }} open {{ ROLES[role] }} jobs ask for most.</p>
    </form>
    <div class="cv-plan">
      <ul class="skills cv-skills">
        <li v-for="n in names" :key="role + n">
          <div>
            <strong>{{ n }}</strong>
            <span>{{ SKILLS[n][0] }}</span>
            <span class="cv-share"><i :style="{ width: shares[n] * 0.7 + '%' }" />{{ shares[n] }}% of jobs</span>
          </div>
          <div class="finder-row" role="radiogroup" :aria-label="n">
            <label v-for="(text, level) in LEVELS" :key="text">
              <input type="radio" :name="role + n" :disabled="!ready" :checked="levels[n] === level" @change="rate(n, level)"><span>{{ text }}</span>
            </label>
          </div>
        </li>
      </ul>
      <section class="cv-result" aria-live="polite" aria-label="Your next works">
        <template v-if="works.length">
          <h3 id="build">{{ works.length === 1 ? 'Build this' : `Build these ${works.length}, in this order` }}</h3>
          <ol class="cv-works">
            <li v-for="w in works" :key="w.n">
              <a :href="withBase(workLink(w))">{{ w.title }}</a>
              <span>{{ w.time }}. Lets you show {{ w.adds.join(', ') }}.</span>
            </li>
          </ol>
        </template>
        <template v-else>
          <h3 id="build">You can show all {{ names.length }}</h3>
          <p>Then your problem isn't the work. Repair the words below, and send more applications.</p>
        </template>
        <p class="cv-blocks" aria-hidden="true">
          <i v-for="n in shown" :key="n" class="now" /><i v-for="n in added" :key="n" class="soon" /><i v-for="n in open" :key="n" />
        </p>
        <p class="cv-count">You can show <strong>{{ shown.length }}</strong> of {{ names.length }} today<template v-if="works.length">, and <strong>{{ shown.length + added.length }}</strong> after this</template>.</p>
      </section>
    </div>

    <h2 id="repair-a-cv-line">2. Repair a CV line</h2>
    <p>Paste one line from your CV, and change it until everything is ticked.</p>
    <label class="cv-label" for="cv-line">One line from your CV</label>
    <textarea id="cv-line" v-model="line" rows="3" :disabled="!ready" placeholder="Built a chatbot for a clinic using RAG" />
    <p class="cv-buttons">
      <button type="button" class="quiet" :disabled="!ready" @click="tryExample">{{ line ? 'Show another example' : 'Show an example' }}</button>
      <button v-if="line" type="button" class="quiet" @click="line = ''">Empty it</button>
    </p>
    <div v-if="checks.length" aria-live="polite">
      <ul class="cv-checks">
        <li v-for="c in checks" :key="c.title" :class="{ ok: c.ok }">
          <b aria-hidden="true">{{ c.ok ? '✓' : '!' }}</b>
          <div><strong>{{ c.title }}<span class="visually-hidden">{{ c.ok ? ': yes' : ': not yet' }}</span></strong><span v-if="!c.ok">{{ c.tip }}</span></div>
        </li>
      </ul>
      <p v-if="!wrong.length" class="cv-good"><Doel mood="happy" :size="64" quiet /> <span>A strong line. Now the real test: <strong>is every number true?</strong> An interviewer will ask how you measured it.</span></p>
      <p class="ready-note">This looks at the shape of your line. It can't know if the work is good, or if the words are true.</p>
    </div>

    <h2 id="compare-with-a-job-post">3. Compare with a job post</h2>
    <p>Found a job you like? See what it asks for, and what your CV forgets to say.</p>
    <div class="cv-two">
      <div><label class="cv-label" for="cv-post">The whole job post</label><textarea id="cv-post" v-model="post" rows="8" :disabled="!ready" /></div>
      <div><label class="cv-label" for="cv-text">Your CV as text, if you want</label><textarea id="cv-text" v-model="cv" rows="8" :disabled="!ready" /></div>
    </div>
    <div v-if="result" class="cv-match" aria-live="polite">
      <ul v-if="result.years || result.place" class="cv-first">
        <li v-if="result.years"><strong>It asks for {{ result.years }} {{ result.years === 1 ? 'year' : 'years' }}.</strong> {{ result.years <= 3 ? 'With finished works, apply even if you have less.' : result.years <= 5 ? 'A stretch without paid experience. Apply if you have most of the rest.' : 'Made for a senior. Look in the same company for an easier door.' }}</li>
        <li v-if="result.place"><strong>Check the place first.</strong> The post says: "{{ result.place }}"</li>
      </ul>
      <p v-if="!result.count">I found none of the {{ Object.keys(patterns).length }} skills that I know in this text. Did you paste the whole post?</p>
      <template v-for="([title, tip], id) in GROUPS" :key="id">
        <section v-if="result.groups[id].length" :class="['cv-group', id]">
          <h3 :id="`match-${id}`">{{ title }}</h3>
          <p>{{ tip }}</p>
          <ul>
            <li v-for="s in result.groups[id]" :key="s.name">
              <strong>{{ s.name }}</strong>
              <q>{{ s.cut[0] ? '…' : '' }}{{ s.around[0] }}<mark>{{ s.around[1] }}</mark>{{ s.around[2] }}{{ s.cut[1] ? '…' : '' }}</q>
              <a v-if="id === 'missing' || id === 'prove'" :href="withBase(SKILLS[s.name][1])">{{ id === 'missing' ? 'Learn it' : 'Look again' }}</a>
            </li>
          </ul>
        </section>
      </template>
      <p v-if="result.count" class="ready-note">This searches for words, so it can miss a skill that is described differently. It uses your answers from part 1, too. Never add a word to your CV that you can't explain.</p>
    </div>
    <p v-else-if="post.trim()" class="ready-note">Paste the whole post, and not only the title.</p>
  </div>
</template>
