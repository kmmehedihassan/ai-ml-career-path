// Copy the repo's Markdown into site/pages, so the guides have one source.
// Links to pages become site links. Links to code and data go to GitHub.
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const site = path.dirname(fileURLToPath(import.meta.url))
const repo = path.dirname(site)
const out = path.join(site, 'pages')
const GITHUB = 'https://github.com/kmmehedihassan/ai-ml-career-path'

// Repo folders that become site sections, in reading order.
const FOLDERS = ['roadmap', 'lessons', 'theory', 'exercises', 'examples', 'interview', 'career', 'reference', 'templates']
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

function rewrite(href, from) {
  if (/^(https?:|mailto:|#)/.test(href)) return href
  const [target, hash] = href.split('#')
  const file = path.posix.normalize(path.posix.join(path.posix.dirname(from), target))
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
  const figure = line.match(/^(\s*)!\[(.+)\]\((?:\.\.\/)?figures\/([\w-]+)\.svg\)$/)
  if (figure) return `${figure[1]}<Fig name="${figure[3]}" ratio="${ratio(figure[3])}" alt="${figure[2].replace(/"/g, '&quot;')}" />`
  const demo = line.match(/^\*\*Play with it:\*\* \[(.+)\]\(\S+\/play#([\w-]+)\)$/)
  if (demo) return `<Play name="${demo[2]}" title="${demo[1]}" />`
  return line
}

// Overview tables read better as cards with pictures.
function decorate(file, text) {
  const folder = { 'lessons/README.md': 'lessons', 'theory/README.md': 'theory' }[file]
  if (folder) return text.replace(/(\n\|.*)+\n/, `\n<Gallery folder="${folder}" />\n`)
  if (file === 'START-HERE.md') return text.replace('## Where do I begin?\n', '## Where do I begin?\n\nAnswer three questions, or use the table below.\n\n<Finder />\n')
  return text
}

fs.rmSync(out, { recursive: true, force: true })
for (const [from, to] of pages) {
  if (from === 'README.md') continue
  let inCode = false
  const text = decorate(from, fs.readFileSync(path.join(repo, from), 'utf8')).split('\n').map((line) => {
    if (/^\s*```/.test(line)) inCode = !inCode
    return inCode ? line : enrich(line).replace(/\]\(([^)\s]+)\)/g, (_, href) => `](${rewrite(href, from)})`)
  }).join('\n')
  const target = path.join(out, to)
  fs.mkdirSync(path.dirname(target), { recursive: true })
  const lang = to === 'bangla.md' ? '---\nlang: bn\n---\n\n' : ''
  fs.writeFileSync(target, lang + text)
}
fs.cpSync(path.join(site, 'custom'), out, { recursive: true })
fs.cpSync(path.join(site, 'public'), path.join(out, 'public'), { recursive: true })
for (const file of fs.readdirSync(path.join(repo, 'figures')).filter((f) => f.endsWith('.svg'))) {
  fs.mkdirSync(path.join(out, 'public/figures'), { recursive: true })
  fs.copyFileSync(path.join(repo, 'figures', file), path.join(out, 'public/figures', file))
}
fs.writeFileSync(path.join(out, 'sources.json'), JSON.stringify(Object.fromEntries([...pages].map(([a, b]) => [b, a]))))
console.log(`${pages.size - 1} pages copied`)
