import fs from 'node:fs'
import { createHash } from 'node:crypto'
import path from 'node:path'
import { gzipSync } from 'node:zlib'
import { defineConfig } from 'vitepress'
import taskLists from 'markdown-it-task-lists'

const pages = path.resolve(import.meta.dirname, '../pages')
const sources = JSON.parse(fs.readFileSync(path.join(pages, 'sources.json'), 'utf8'))
const GITHUB = 'https://github.com/kmmehedihassan/ai-ml-career-path'
const URL = 'https://kmmehedihassan.github.io/ai-ml-career-path/'
const DESCRIPTION = 'A free, simple path from your first Python script to an AI or ML engineering job: roadmap, lessons, theory, exercises and interview questions.'

const titleOf = (file) =>
  fs.readFileSync(path.join(pages, file), 'utf8').match(/^# (.+)$/m)[1].replace(/^(Lesson|Exercise) \d+: /, '').replace(/, step by step$/, '')

// Numbered pages in order, then the named extras.
function section(text, folder, extras = []) {
  const numbered = fs.readdirSync(path.join(pages, folder)).filter((f) => /^\d/.test(f)).sort()
  return {
    text,
    collapsed: true,
    items: [
      { text: 'Overview', link: `/${folder}/` },
      ...numbered.map((f) => ({ text: `${parseInt(f)}. ${titleOf(`${folder}/${f}`)}`, link: `/${folder}/${f.slice(0, -3)}` })),
      ...extras.map((f) => ({ text: titleOf(`${folder}/${f}.md`), link: `/${folder}/${f.replace(/index$/, '')}` })),
    ],
  }
}

const sidebar = [
  { text: 'Today', link: '/today' },
  { text: 'Start here', link: '/start' },
  section('Roadmap', 'roadmap', ['first-week', 'phase-1-foundations', 'phase-2-machine-learning', 'phase-3-deep-learning',
    'phase-4-llms-rag-agents', 'phase-5-ship-it', 'phase-6-get-hired', 'fast-track', 'study-habits', 'projects', 'resources']),
  section('Basics, from zero', 'basics'),
  section('Lessons', 'lessons'),
  section('Theory', 'theory', ['memory-tricks']),
  { text: 'Practice', collapsed: true, items: [
    { text: 'Sandbox', link: '/sandbox' },
    { text: 'Guess the output', link: '/predict' },
    { text: 'Ideas you can move', link: '/play' },
    { text: 'Watch how AI works', link: '/watch' },
    { text: 'Quiz', link: '/quiz' },
    { text: 'Runnable examples', link: '/examples/' },
    { text: 'First API', link: '/examples/first_api/' },
    { text: 'Tabular ML', link: '/examples/tabular_ml/' },
    { text: 'Mini RAG', link: '/examples/mini_rag/' },
    { text: 'Model API', link: '/examples/model_api/' },
    { text: 'Chat page', link: '/examples/chat_page/' },
    { text: 'MCP server', link: '/examples/mcp_server/' },
  ] },
  section('Coding exercises', 'exercises'),
  { text: 'Make your CV stronger', link: '/cv' },
  { text: 'Short job prep', link: '/prep' },
  { text: 'Mock interview', link: '/mock' },
  section('Interviews', 'interview', ['ai-engineer-prep', 'ml-engineer-prep']),
  section('Career', 'career', ['market', 'roles', 'cv-works', 'getting-hired']),
  section('Reference and templates', 'reference', ['glossary', 'cheatsheet']),
  { text: 'My progress', link: '/progress' },
  { text: 'Use it offline', link: '/offline' },
  { text: 'বাংলা', collapsed: true, items: [
    { text: 'শুরু', link: '/bangla' },
    { text: 'প্রথম সাত দিন', link: '/roadmap/bn/first-week' },
    { text: 'লেসন ১: প্রথম প্রোগ্রাম', link: '/basics/bn/01-your-first-program' },
    { text: 'লেসন ২: সিদ্ধান্ত নেওয়া', link: '/basics/bn/02-decisions' },
    { text: 'লেসন ৩: Loop', link: '/basics/bn/03-loops' },
    { text: 'সপ্তাহ ১ থেকে ৮', link: '/roadmap/bn/phase-1-foundations' },
  ] },
]
// The career folder has no overview page; templates sit with the reference.
sidebar[12].items.shift()
sidebar[13].items.push({ text: 'Templates', link: '/templates/' })

// Make the same heading anchors as GitHub, so shared links work in both places.
const slugify = (s) =>
  s.trim().toLowerCase().replace(/[^\p{L}\p{M}\p{N}\- _]/gu, '').replace(/ /g, '-')

export default defineConfig({
  title: 'AI/ML career path',
  description: DESCRIPTION,
  lang: 'en',
  base: '/ai-ml-career-path/',
  srcDir: 'pages',
  cleanUrls: true,
  sitemap: { hostname: URL },
  ignoreDeadLinks: [/^http:\/\/127\.0\.0\.1/],
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: '/ai-ml-career-path/icon.svg' }],
    ['link', { rel: 'manifest', href: '/ai-ml-career-path/manifest.webmanifest' }],
    ['link', { rel: 'apple-touch-icon', href: '/ai-ml-career-path/icon-full.png' }],
    ['meta', { name: 'theme-color', content: '#1d3fa8' }],
    ['meta', { property: 'og:type', content: 'website' }],
    ['meta', { property: 'og:image', content: URL + 'share.png' }],
    ['meta', { name: 'twitter:card', content: 'summary_large_image' }],
  ],
  transformHead: ({ pageData }) => [
    ['meta', { property: 'og:title', content: pageData.title || 'AI/ML career path' }],
    ['meta', { property: 'og:description', content: pageData.description || DESCRIPTION }],
  ],
  markdown: {
    anchor: { slugify },
    config(md) {
      md.use(taskLists, { enabled: true, label: true })
      const fence = md.renderer.rules.fence
      md.renderer.rules.fence = (tokens, i, options, env, self) => {
        const info = tokens[i].info.trim()
        if (info === 'mermaid') return `<Diagram code="${encodeURIComponent(tokens[i].content)}" />`
        const html = fence(tokens, i, options, env, self)
        // Code on these pages runs in the sandbox. "python no-run" marks the few blocks that can't.
        const runs = /^(python|sql|python error)$/.test(info) && /^(basics|lessons|theory|interview)\//.test(env.relativePath)
        return runs ? html.replace(/<\/div>\s*$/, `<button type="button" class="try-code" data-lang="${info.split(' ')[0]}">Try it</button></div>`) : html
      }
    },
  },
  themeConfig: {
    logo: '/icon.svg',
    nav: [
      { text: 'Today', link: '/today' },
      { text: 'My path', link: '/#path', activeMatch: '/week/' },
      { text: 'Learn', activeMatch: '/(start|roadmap|basics|lessons|theory|watch)', items: [
        { text: 'How it works', link: '/start' },
        { text: 'Basics, from zero', link: '/basics/' },
        { text: 'Lessons', link: '/lessons/' },
        { text: 'Theory', link: '/theory/' },
        { text: 'Watch how AI works', link: '/watch' },
        { text: 'The plan on one page', link: '/roadmap/' },
      ] },
      { text: 'Practice', activeMatch: '/(sandbox|predict|exercises|play|quiz)', items: [
        { text: 'Sandbox: Python and SQL', link: '/sandbox' },
        { text: 'Guess the output', link: '/predict' },
        { text: 'Coding exercises', link: '/exercises/' },
        { text: 'Ideas you can move', link: '/play' },
        { text: 'Quiz', link: '/quiz' },
      ] },
      { text: 'Job prep', activeMatch: '/(cv|prep|mock|interview|career)', items: [
        { text: 'What the market asks for', link: '/career/market' },
        { text: 'Make your CV stronger', link: '/cv' },
        { text: 'Short prep: 3 to 14 days', link: '/prep' },
        { text: 'Mock interview', link: '/mock' },
        { text: 'Interview questions', link: '/interview/' },
        { text: 'Getting hired', link: '/career/getting-hired' },
      ] },
      { text: 'বাংলা', link: '/bangla' },
    ],
    sidebar,
    outline: { level: [2, 3] },
    search: { provider: 'local' },
    socialLinks: [{ icon: 'github', link: GITHUB }],
    editLink: {
      // Set for each page in transformPageData below.
      pattern: ({ frontmatter }) => frontmatter.source,
      text: 'Fix a mistake on this page',
    },
    footer: { message: `Free to use and copy under the <a href="${GITHUB}/blob/main/LICENSE">MIT License</a>.` },
  },
  transformPageData(page) {
    page.frontmatter.source ||= `${GITHUB}/edit/main/${sources[page.relativePath] || `site/custom/${page.relativePath}`}`
  },
  // Tell search engines and screen readers which pages are in Bangla.
  transformHtml: (html, id, { pageData }) =>
    pageData.frontmatter.lang === 'bn' ? html.replace('<html lang="en"', '<html lang="bn"') : html,
  // The list of files for offline use, with the size a visitor would download.
  buildEnd({ outDir }) {
    const files = fs.readdirSync(outDir, { recursive: true, withFileTypes: true }).filter((f) => f.isFile())
      .map((f) => path.relative(outDir, path.join(f.parentPath, f.name)).replaceAll(path.sep, '/'))
      .filter((f) => !/^(offline\.json|sitemap\.xml|share\.png|sw\.js|hashmap\.json|vp-icons\.css|404\.html|\.nojekyll)$/.test(f)).sort()
    const hash = createHash('sha256')
    let bytes = 0
    for (const f of files) {
      const body = fs.readFileSync(path.join(outDir, f))
      hash.update(f).update(body)
      bytes += gzipSync(body).length
    }
    fs.writeFileSync(path.join(outDir, 'offline.json'), JSON.stringify({ build: hash.digest('hex').slice(0, 12), bytes, files: files.map((f) => f.replace(/(^|\/)index\.html$/, '$1').replace(/\.html$/, '')) }))
  },
  // Whose site is this? GitHub tells us when it builds. See theme/account-config.js.
  vite: { define: { __OWNER__: JSON.stringify(process.env.GITHUB_REPOSITORY_OWNER || 'kmmehedihassan') }, worker: { format: 'es' }, build: { chunkSizeWarningLimit: 2000 } },
})
