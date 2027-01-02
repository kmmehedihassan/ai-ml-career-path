// Read the weekly plan and the questions from the guides at build time.
import fs from 'node:fs'
import path from 'node:path'
import { createMarkdownRenderer } from 'vitepress'

const pages = path.resolve(import.meta.dirname, '../../pages')
const text = (file) => fs.readFileSync(path.join(pages, file), 'utf8')

const BANKS = [
  ['Starter', 'interview/00-starter.md'],
  ['ML basics', 'interview/02-machine-learning.md'],
  ['Deep learning', 'interview/03-deep-learning.md'],
  ['LLMs, RAG and agents', 'interview/04-llm-rag-agents.md'],
  ['Python and SQL', 'interview/01-python-sql.md'],
  ['MLOps', 'interview/05-mlops.md'],
  ['Statistics', 'interview/08-statistics.md'],
  ['Scenarios', 'interview/09-scenarios.md'],
]
const CARD = /^### (.+?)\n+<details>\s*<summary>.*?<\/summary>\n([\s\S]*?)<\/details>/gm

const slug = (s) => s.trim().toLowerCase().replace(/[^\p{L}\p{N}\- _]/gu, '').replace(/ /g, '-')
const plain = (html) => html.replace(/<[^>]+>/g, '').replace(/&quot;/g, '"').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').trim()

// One entry for each week, read from the step-by-step phase guides.
// A step is: - [ ] **Learn, 1 h:** title, then a "How" line and a "Done when" line.
const STEP = /^- \[ \] (\*\*(\w+), (\d+) h:\*\* (.+))\n  - \*\*How:\*\* (.+)\n  - \*\*Done when:\*\* (.+)$/gm
function phases(md, block) {
  return fs.readdirSync(path.join(pages, 'roadmap')).filter((f) => /^phase-/.test(f)).sort().map((file) => {
    const page = text(`roadmap/${file}`)
    return {
      name: page.match(/^# Phase \d+: (.+?), step by step$/m)[1],
      outcome: md(page.match(/^\*\*Weeks .+?\*\* At the end (.+)$/m)[1].replace(/^./, (c) => c.toUpperCase())),
      weeks: page.split(/^## (?=Week \d)/m).slice(1).map((part) => {
        const [, n, title] = part.match(/^Week (\d+): (.+)$/m)
        const heading = slug(part.split('\n')[0])
        // Everything after "Move on when", such as help for a hard week.
        const notes = part.split(/^\*\*Move on when:.+$/m)[1].split(/^\*\*(?:You can now|Next):/m)[0].trim()
        return {
          n: +n,
          title,
          page: `roadmap/${file}`,
          heading,
          link: `/week/${n}`,
          idea: md(part.match(/\*\*The idea:\*\* (.+)/)[1].replace(/^./, (c) => c.toUpperCase())),
          done: md(part.match(/\*\*Move on when:\*\* (.+)/)[1]),
          notes: notes && block(notes),
          steps: [...part.matchAll(STEP)].map(([, line, kind, hours, title, how, done]) => ({
            kind, hours: +hours, html: md(title), name: plain(md(title)), how: md(how.replace(/([^.!?"])$/, '$1.')), done: md(done),
            links: [...title.matchAll(/\[((?:[^\[\]])+)\]\((\/[^)]+)\)/g)].map(([, text, href]) => ({ text, href })),
            key: `${heading}|${plain(md(line))}`,
          })),
        }
      }),
    }
  })
}

// The short prep page for one role: skills, questions and three plans.
function prep(md, name, file) {
  const page = `interview/${file}.md`
  const body = text(page)
  const part = (heading) => body.split(/^## /m).find((p) => p.startsWith(heading + '\n'))
  const ticks = (heading) => [...part(heading).matchAll(/^- \[ \] (.+)$/gm)].map((m) => ({ html: md(m[1]), key: `${slug(heading)}|${plain(md(m[1]))}` }))
  return {
    name, page,
    link: `/interview/${file}`,
    job: md(body.match(/\*\*The job in one line:\*\* (.+)/)[1].replace(/^./, (c) => c.toUpperCase())),
    checks: md(body.match(/\*\*What they really check:\*\* (.+)/)[1].replace(/^./, (c) => c.toUpperCase())),
    skills: ticks('Can you explain these?').map((s) => {
      const [, title, rest, link] = s.html.match(/^<strong>(.+?):<\/strong> (.+) \((<a .+?<\/a>)\)$/)
      return { title, rest: rest[0].toUpperCase() + rest.slice(1), link }
    }),
    questions: [...part('Twelve questions to practise first').matchAll(/^\d+\. \[(.+)\]\(/gm)].map((m) => m[1]),
    plans: [[3, 'Three-day plan'], [7, 'Seven-day plan'], [14, 'Fourteen-day plan']].map(([days, h]) => ({ days, steps: ticks(h) })),
  }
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
      cards: [...text(file).matchAll(CARD)].map((m) => ({ text: m[1], q: inline(m[1]), a: block(m[2].trim()) })),
    }))
    const asked = JSON.parse(text('checks.json'))
    const checks = {}
    for (const [name, folder] of [['Basics', 'basics'], ['Lessons', 'lessons'], ['Theory', 'theory']]) {
      const cards = []
      for (const [page, { from, list }] of Object.entries(asked).filter(([p]) => p.startsWith(`/${folder}/`)).sort(([a], [b]) => (a < b ? -1 : 1))) {
        const made = list.map(({ q, a }) => ({ from, q: inline(q), a: block(a) }))
        // A Bangla lesson asks the same questions, so an answer there counts for the English card.
        const original = asked[page.replace('/bn/', '/')].list
        checks[page] = { from, cards: made.map((c, i) => ({ q: c.q, a: c.a, key: inline(original[i].q) })) }
        if (!page.includes('/bn/')) cards.push(...made)
      }
      topics.push({ name, cards })
    }
    const roles = { ai: prep(inline, 'AI engineer', 'ai-engineer-prep'), ml: prep(inline, 'ML engineer', 'ml-engineer-prep') }
    // "Tell me about a failure", with what the interviewer wants to hear.
    const behaviour = [...text('interview/07-behavioural.md').split('## Common questions')[1].split(/^## /m)[0].matchAll(/^\| (.+?) \| (.+?) \| (.+?) \|$/gm)].slice(1)
      .filter(([, q]) => !/^-+$/.test(q))
      .map(([, q, want, avoid]) => ({ text: q, q: inline(q), a: block(`**They want to see:** ${want}\n\n**Avoid:** ${avoid}\n\nTell it as a story: a short situation, then what **you** did, then the result.`) }))
    return { checks, behaviour, roles, phases: phases(inline, block), topics, exercises: JSON.parse(text('exercises.json')), cards: { basics: cards('basics'), lessons: cards('lessons'), theory: cards('theory') } }
  },
}
