// Test the thinking behind the CV page: node check_cv.mjs
import assert from 'node:assert/strict'
import fs from 'node:fs'
import { SKILLS, WORKS, checkLine, chooseWorks, findSkills, mostAsked, readPost, workLink } from './.vitepress/theme/cv.js'

const json = (f) => JSON.parse(fs.readFileSync(new URL(`../market/${f}`, import.meta.url), 'utf8'))
const patterns = json('skills.json'), market = json('results.json')
const page = fs.readFileSync(new URL('../career/cv-works.md', import.meta.url), 'utf8')

// The counts, the patterns, the tool and the guide talk about the same skills and works.
assert.deepEqual(Object.keys(SKILLS).sort(), Object.keys(patterns).sort())
assert.deepEqual(Object.keys(market.ai.skills).sort(), Object.keys(patterns).sort())
for (const w of WORKS) {
  assert.ok(page.includes(`## Work ${w.n}: ${w.title}\n`), w.title)
  assert.ok(page.split(`## Work ${w.n}:`)[1].split('## ')[0].includes(`**Time:** ${w.time}`), `${w.title}: time`)
  w.proves.forEach((n) => assert.ok(patterns[n], n))
  assert.match(workLink(w), /^\/career\/cv-works#work-\d-[a-z-]+$/)
}

for (const [name, [, link]] of Object.entries(SKILLS)) {
  const file = new URL(`..${link.split('#')[0]}`, import.meta.url).pathname
  assert.ok(link === '/sandbox' || fs.existsSync(`${file}.md`) || fs.existsSync(`${file}README.md`), `${name}: ${link}`)
}

const names = (role) => mostAsked(market[role].skills)
const pick = (role, levels = {}) => chooseWorks(market[role].skills, names(role), levels).map((w) => w.n)
assert.deepEqual(pick('ai'), [1, 2, 3])
assert.ok(pick('ml').includes(7))
assert.deepEqual(pick('ai', Object.fromEntries(names('ai').map((n) => [n, 2]))), [])
// Nothing that builds on an assistant comes before there is one.
for (const n of names('ai')) {
  const works = pick('ai', { [n]: 2 })
  if (works.some((w) => [3, 4, 5].includes(w)) && !['Agents', 'RAG or retrieval'].includes(n)) assert.ok(works.some((w) => [1, 2, 7].includes(w)), n)
}

const failed = (line) => checkLine(line).filter((c) => !c.ok).map((c) => c.title)
assert.deepEqual(checkLine('  '), [])
assert.deepEqual(failed('Built an assistant over 400 pages of university rules; splitting by heading raised correct answers from 58% to 81% on 50 test questions.'), [])
assert.deepEqual(failed('- Cut the time to write a quotation for a print shop from 25 to 4 minutes with a small web form and one prompt.'), [])
assert.equal(failed('Worked on various AI projects using Python 3.12 and GPT-5 in 2026').includes('Has a number that you measured'), true)
assert.ok(failed('Responsible for developing robust chatbots').length >= 5)
assert.ok(failed('Built an assistant over [n] pages for a clinic').includes('Is filled in'))

const post = 'We need 3+ years of experience with Python and RAG. You will build agents and run evals.\nYou must be based in the US. Experience with React is a plus.'
assert.deepEqual(Object.keys(findSkills(post, patterns)).sort(), ['Agents', 'Evaluation', 'Python', 'RAG or retrieval', 'React or front end'])
const r = readPost(post, 'I built a RAG system in Python.', patterns, { 'Agents': 2, 'Evaluation': 1 })
assert.deepEqual(r.groups.say.map((s) => s.name), ['Agents'])
assert.deepEqual(r.groups.prove.map((s) => s.name), ['Evaluation'])
assert.deepEqual(r.groups.ready.map((s) => s.name).sort(), ['Python', 'RAG or retrieval'])
assert.deepEqual(r.groups.missing.map((s) => s.name), ['React or front end'])
assert.equal(r.years, 3)
assert.match(r.place, /based in the US/)
console.log('OK: the CV page chooses, checks and compares as expected')
