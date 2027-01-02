// Copy the repo's Markdown into site/pages, so the guides have one source.
// Links to pages become site links. Links to code and data go to GitHub.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { guide, isLesson, questions } from './guide.mjs'
import { findTasks } from './tasks.mjs'

const site = path.dirname(fileURLToPath(import.meta.url))
const repo = path.dirname(site)
const out = path.join(site, 'pages')
const SITE = 'https://kmmehedihassan.github.io/ai-ml-career-path'
const GITHUB = 'https://github.com/kmmehedihassan/ai-ml-career-path'

// Repo folders that become site sections, in reading order.
const FOLDERS = ['roadmap', 'basics', 'lessons', 'theory', 'exercises', 'examples', 'interview', 'career', 'reference', 'templates']
const ROOT_PAGES = { 'START-HERE.md': 'start.md', 'README.bn.md': 'bangla.md', 'PROGRESS.md': 'progress.md', 'CONTRIBUTING.md': 'contributing.md' }

const pages = new Map(Object.entries(ROOT_PAGES))
pages.set('README.md', 'index.md') // the site has its own front page
for (const folder of FOLDERS) {
  for (const entry of fs.readdirSync(path.join(repo, folder), { recursive: true })) {
    const file = path.posix.join(folder, entry.split(path.sep).join('/'))
    if (!file.endsWith('.md') || file.includes('mini_rag/docs/') || file.includes('/.')) continue
    pages.set(file, file.replace(/README\.md$/, 'index.md'))
  }
}

// Each coding exercise gets its own page, with an editor.
const READ_FIRST = {
  '01': ['lists and dictionaries', '/basics/05-lists-and-dictionaries'], '02': ['SQL: joins and windows', '/basics/12-sql-joins'], '03': ['lesson 3', '/lessons/03-metrics'], '04': ['lesson 4', '/lessons/04-honest-evaluation'],
  '05': ['lesson 2', '/lessons/02-gradient-descent'], '06': ['linear models', '/theory/02-linear-models'], '07': ['lesson 5', '/lessons/05-trees-and-boosting'],
  '08': ['clustering and PCA', '/theory/05-clustering-and-pca'], '09': ['lesson 7', '/lessons/07-tokens-and-sampling'], '10': ['lesson 8', '/lessons/08-attention'],
  '11': ['lesson 9', '/lessons/09-rag'], '12': ['lesson 11', '/lessons/11-agents'], '13': ['coding patterns', '/interview/10-coding-patterns'],
  '14': ['lesson 6', '/lessons/06-neural-networks'], '15': ['lesson 7', '/lessons/07-tokens-and-sampling'], '16': ['lesson 9', '/lessons/09-rag'],
  '17': ['lesson 12', '/lessons/12-shipping'], '18': ['the statistics questions', '/interview/08-statistics'], '19': ['lesson 12', '/lessons/12-shipping'],
  '20': ['lesson 11', '/lessons/11-agents'],
}
const exercises = [...fs.readFileSync(path.join(repo, 'exercises/README.md'), 'utf8')
  .matchAll(/^\| (\d\d) \| \[(.+?)\]\(starter\/(\w+)\.py\) \| (\w+) \| (.+?) \| (.+?) \|$/gm)]
  .map(([, n, title, name, level, learn]) => ({ n, title, name, level, learn, link: `/exercises/${n}-${name.slice(5).replace(/_/g, '-')}` }))

function writeExercises() {
  const source = (folder, file) => fs.readFileSync(path.join(repo, 'exercises', folder, `${file}.py`), 'utf8')
  const data = path.join(out, 'public/exercises-data')
  fs.mkdirSync(data, { recursive: true })
  for (const e of exercises) {
    const starter = source('starter', e.name)
    fs.writeFileSync(path.join(data, `${e.name}.json`), JSON.stringify({
      starter, solution: source('solutions', e.name), test: source('tests', `test_ex${e.n}`), helper: source('tests', 'helper'),
    }))
    const first = READ_FIRST[e.n]
    fs.writeFileSync(path.join(out, `${e.link.slice(1)}.md`), `---
aside: false
source: ${GITHUB}/blob/main/exercises/starter/${e.name}.py
---

# Exercise ${+e.n}: ${e.title}

**Level:** ${e.level}. **You will understand:** ${e.learn[0].toLowerCase() + e.learn.slice(1)}.${first ? ` **Read first:** [${first[0]}](${first[1]}).` : ''}

<Exercise name="${e.name}" />
`)
  }
  fs.writeFileSync(path.join(out, 'exercises.json'), JSON.stringify(exercises))
}

function rewrite(href, from) {
  if (href.startsWith('site:')) return href.slice(5)
  const own = href.match(/\/ai-ml-career-path\/((?:today|sandbox|predict|mock|offline|play|quiz|prep|cv|watch|account|privacy)(?:#.+)?)$/)
  if (own && href.startsWith(SITE) && from !== 'PROGRESS.md') return `/${own[1]}`
  if (/^(https?:|mailto:|#)/.test(href)) return href
  const [target, hash] = href.split('#')
  const file = path.posix.normalize(path.posix.join(path.posix.dirname(from), target))
  const exercise = exercises.find((e) => file === `exercises/starter/${e.name}.py`)
  if (exercise) return exercise.link
  const page = pages.get(file)
  if (page) return '/' + page.replace(/(index)?\.md$/, '') + (hash ? '#' + hash : '')
  const full = path.join(repo, file)
  if (!fs.existsSync(full)) throw new Error(`${from}: broken link ${href}`)
  return `${GITHUB}/${fs.statSync(full).isDirectory() ? 'tree' : 'blob'}/main/${file}`
}

// A figure's height depends on its width, so the page can leave room for it.
function ratio(name) {
  const [, , , w, h] = fs.readFileSync(path.join(repo, 'figures', `${name}.svg`), 'utf8').match(/viewBox="(\S+) (\S+) (\S+) (\S+)"/)
  return (w / h).toFixed(3)
}

// Figures get a dark version, and demo links become the demo itself.
function enrich(line) {
  const figure = line.match(/^(\s*)!\[(.+)\]\((?:\.\.\/)*figures\/([\w-]+)\.svg\)$/)
  if (figure) return `${figure[1]}<Fig name="${figure[3]}" ratio="${ratio(figure[3])}" alt="${figure[2].replace(/"/g, '&quot;')}" />`
  const demo = line.match(/^\*\*Play with it:\*\* \[(.+)\]\(\S+\/play#([\w-]+)\)$/)
  if (demo) return `<Play name="${demo[2]}" title="${demo[1]}" />`
  const movie = line.match(/^\*\*Watch it move:\*\* \[(.+)\]\(\S+\/watch#([\w-]+)\)$/)
  if (movie) return `<Movie name="${movie[2]}" title="${movie[1]}" />`
  return line
}

// "[exercise 05](../exercises/README.md)" can go straight to exercise 5 here.
const byNumber = (n) => exercises.find((e) => e.n === n)
function toExercise(line) {
  // "Exercises [09 and 10](...)" becomes two links, each with its name.
  const name = (n) => `[${+n}: ${byNumber(n).title}](site:${byNumber(n).link})`
  line = line.replace(/[Ee]xercises \[(\d\d(?:(?:,| and) \d\d)*)\]\([./]*exercises\/README\.md\)/g, (all, numbers) =>
    `${all[0]}xercises ${numbers.replace(/\d\d/g, name)}`)
  line = line.replace(/\[Exercise (\d\d)\]\([./]*exercises\/README\.md\)/g, (_, n) => `[Exercise ${+n}: ${byNumber(n).title}](site:${byNumber(n).link})`)
  return line.replace(/\[((?:exercise|এক্সারসাইজ) (\d\d))\]\([./]*exercises\/README\.md\)/g, (_, text, n) =>
    `[${text}](site:${exercises.find((e) => e.n === n).link})`)
}

// Overview tables read better as cards with pictures.
function decorate(file, text) {
  const folder = { 'basics/README.md': 'basics', 'lessons/README.md': 'lessons', 'theory/README.md': 'theory' }[file]
  if (folder) return text.replace(/(\n\|.*)+\n/, `\n<Gallery folder="${folder}" />\n`)
  const role = { 'interview/ai-engineer-prep.md': 'AI engineer', 'interview/ml-engineer-prep.md': 'ML engineer' }[file]
  if (role) return text.replace('## Can you explain these?', `**Quicker:** [the job prep tool](site:/prep) finds your weakest topics and runs the questions for you.\n\n## Can you explain these?`)
  if (file === 'exercises/README.md') return text.replace(/(\n\|.*)+\n/, '\n<ExerciseList />\n')
  if (file === 'START-HERE.md') return text.replace('## Where do I begin?\n', '## Where do I begin?\n\nAnswer three questions, or use the table below.\n\n<Finder />\n')
  return text
}

// A task becomes an editor. Its answer stays below, as a fold-out.
function addTasks(file, text) {
  findTasks(text).forEach(({ whole, label, title, mode, starter, goal, more }, i) => {
    const spec = encodeURIComponent(JSON.stringify({ mode, starter, goal }))
    const prompt = whole.slice(whole.indexOf('\n'), whole.indexOf('```'))
    text = text.replace(whole, () => `### ${label}: ${title}\n${prompt}\n<Task id="${path.basename(file, '.md')}-${i + 1}" spec="${spec}" />\n\n${more}`)
  })
  return text
}

// One page for each week, where the steps are shown one at a time.
const weekSources = {}
function writeWeeks() {
  fs.mkdirSync(path.join(out, 'week'), { recursive: true })
  for (const file of fs.readdirSync(path.join(repo, 'roadmap')).filter((f) => /^phase-/.test(f))) {
    for (const [, n, title] of fs.readFileSync(path.join(repo, 'roadmap', file), 'utf8').matchAll(/^## Week (\d+): (.+)$/gm)) {
      weekSources[`week/${n}.md`] = `roadmap/${file}`
      fs.writeFileSync(path.join(out, `week/${n}.md`), `---
layout: page
title: "Week ${n}: ${title}"
description: "Week ${n} of 36, one step at a time: what to do, how to do it, and when it is done."
sidebar: false
aside: false
---

<Week :n="${n}" />
`)
    }
  }
}

const checks = {}       // the questions at the end of each lesson, for the quiz and for the lesson itself
const link = (line, from) => enrich(toExercise(line)).replace(/\]\(([^)\s]+)\)/g, (_, href) => `](${rewrite(href, from)})`)

fs.rmSync(out, { recursive: true, force: true })
for (const [from, to] of pages) {
  if (from === 'README.md') continue
  let inCode = false
  const source = fs.readFileSync(path.join(repo, from), 'utf8')
  if (isLesson(from)) checks[`/${to.slice(0, -3)}`] = { from: source.match(/^# (.+)$/m)[1].replace(/^Lesson \d+: /, ''), list: questions(source).map(({ q, a }) => ({ q: link(q, from), a: link(a, from) })) }
  const text = guide(from, addTasks(from, decorate(from, source))).split('\n').map((line) => {
    if (/^\s*```/.test(line)) inCode = !inCode
    return inCode ? line : link(line, from)
  }).join('\n')
  const target = path.join(out, to)
  fs.mkdirSync(path.dirname(target), { recursive: true })
  const lang = to === 'bangla.md' || to.includes('/bn/') ? '---\nlang: bn\n---\n\n' : ''
  fs.writeFileSync(target, lang + text)
}
fs.cpSync(path.join(site, 'custom'), out, { recursive: true })
fs.cpSync(path.join(site, 'public'), path.join(out, 'public'), { recursive: true })
writeExercises()
writeWeeks()
for (const file of fs.readdirSync(path.join(repo, 'figures')).filter((f) => f.endsWith('.svg'))) {
  fs.mkdirSync(path.join(out, 'public/figures'), { recursive: true })
  fs.copyFileSync(path.join(repo, 'figures', file), path.join(out, 'public/figures', file))
}
fs.writeFileSync(path.join(out, 'checks.json'), JSON.stringify(checks))
fs.writeFileSync(path.join(out, 'sources.json'), JSON.stringify({ ...Object.fromEntries([...pages].map(([a, b]) => [b, a])), ...weekSources }))
console.log(`${pages.size - 1} pages copied`)
