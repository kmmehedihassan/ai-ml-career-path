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

const slug = (s) => s.trim().toLowerCase().replace(/[^\p{L}\p{N}\- _]/gu, '').replace(/ /g, '-')
const plain = (html) => html.replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').trim()

// One entry for each week, read from the step-by-step phase guides.
function phases(md) {
  return fs.readdirSync(path.join(pages, 'roadmap')).filter((f) => /^phase-/.test(f)).sort().map((file) => {
    const page = text(`roadmap/${file}`)
    return {
      name: page.match(/^# Phase \d+: (.+?), step by step$/m)[1],
      weeks: page.split(/^## (?=Week \d)/m).slice(1).map((part) => {
        const [, n, title] = part.match(/^Week (\d+): (.+)$/m)
        const heading = slug(part.split('\n')[0])
        return {
          n: +n,
          title,
          page: `roadmap/${file}`,
          heading,
          link: `/roadmap/${file.slice(0, -3)}#${heading}`,
          idea: md(part.match(/\*\*The idea:\*\* (.+)/)[1].replace(/^./, (c) => c.toUpperCase())),
          done: md(part.match(/\*\*Move on when:\*\* (.+)/)[1]),
          steps: [...part.matchAll(/^- \[ \] (.+)$/gm)].map((m) => ({ html: md(m[1]), key: `${heading}|${plain(md(m[1]))}` })),
        }
      }),
    }
  })
}

function cards(folder) {
  return fs.readdirSync(path.join(pages, folder)).filter((f) => /^\d/.test(f)).sort().map((file) => {
    const page = text(`${folder}/${file}`)
    const [, level, minutes] = page.match(/\*\*Level:\*\* (\w+)\. \*\*Time:\*\* (\d+) minutes/)
    const line = page.match(/^> \*\*In one line:\*\* (.+)$/m)[1]
    const [, figure, ratio] = page.match(/<Fig name="([\w-]+)" ratio="([\d.]+)"/)
    return {
      title: page.match(/^# (.+)$/m)[1].replace(/^Lesson \d+: /, ''),
      link: `/${folder}/${file.slice(0, -3)}`,
      level, minutes, figure, ratio,
      line: line[0].toUpperCase() + line.slice(1).replace(/\*\*/g, ''),
    }
  })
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
    return { phases: phases(inline), topics, exercises: JSON.parse(text('exercises.json')), cards: { lessons: cards('lessons'), theory: cards('theory') } }
  },
}
