// Read the weekly plan and the questions from the guides at build time.
import fs from 'node:fs'
import path from 'node:path'
import { createMarkdownRenderer } from 'vitepress'

const pages = path.resolve(import.meta.dirname, '../../pages')
const text = (file) => fs.readFileSync(path.join(pages, file), 'utf8')

const BANKS = [
  ['ML basics', 'interview/02-machine-learning.md'],
  ['Deep learning', 'interview/03-deep-learning.md'],
  ['LLMs, RAG and agents', 'interview/04-llm-rag-agents.md'],
  ['Python and SQL', 'interview/01-python-sql.md'],
  ['MLOps', 'interview/05-mlops.md'],
  ['Statistics', 'interview/08-statistics.md'],
  ['Scenarios', 'interview/09-scenarios.md'],
]
const CARD = /^### (.+?)\n+<details>\s*<summary>.*?<\/summary>\n([\s\S]*?)<\/details>/gm
const CHECK = /^## Check yourself\n([\s\S]*?)<details>\s*<summary>Answers<\/summary>([\s\S]*?)<\/details>/m
const numbered = (s) => [...s.matchAll(/^\d+\. (.+)$/gm)].map((m) => m[1])

function weeks(md) {
  const phases = []
  for (const part of text('roadmap/index.md').split(/^## (?=Phase \d)/m).slice(1)) {
    const name = part.split('\n')[0].match(/^Phase \d+: (.+?) \(/)[1]
    const rows = [...part.matchAll(/^\| (\d+)(?:–(\d+))? \| (.+?) \| (.+?) \| (.+?) \|$/gm)]
    const list = rows.map(([, from, to, learn, build, done]) => ({ from: +from, to: +(to || from), learn: md(learn), build: md(build), done: md(done) }))
    phases.push({ name, weeks: list })
  }
  // Phase 6 is a pair of bullet points in the roadmap, not a table.
  phases.at(-1).weeks = [
    { from: 31, to: 33, learn: md('Go deeper in one track: AI engineer or ML engineer'), build: md('[Your capstone](/roadmap/projects#project-6-your-capstone), for a real user'), done: md('One real person has used it three times') },
    { from: 34, to: 36, learn: md('[The four-week interview plan](/interview/)'), build: md('Applications, [mock interviews](/interview/11-mock-interviews) and [your CV](/templates/cv)'), done: md('You have answered every quiz topic out loud') },
  ]
  return phases
}

export default {
  watch: ['../../pages/**/*.md'],
  async load() {
    const { site } = globalThis.VITEPRESS_CONFIG
    const renderer = await createMarkdownRenderer(pages, {}, site.base)
    const block = (s) => renderer.render(s, { cleanUrls: true })
    const inline = (s) => renderer.renderInline(s, { cleanUrls: true })

    const topics = BANKS.map(([name, file]) => ({
      name,
      cards: [...text(file).matchAll(CARD)].map((m) => ({ q: inline(m[1]), a: block(m[2].trim()) })),
    }))
    for (const [name, folder] of [['Lessons', 'lessons'], ['Theory', 'theory']]) {
      const cards = []
      for (const file of fs.readdirSync(path.join(pages, folder)).filter((f) => /^\d/.test(f)).sort()) {
        const page = text(`${folder}/${file}`)
        const from = page.match(/^# (.+)$/m)[1].replace(/^Lesson \d+: /, '')
        const [, q, a] = page.match(CHECK)
        const answers = numbered(a)
        numbered(q).forEach((question, i) => cards.push({ from, q: inline(question), a: block(answers[i]) }))
      }
      topics.push({ name, cards })
    }
    return { phases: weeks(inline), topics }
  },
}
