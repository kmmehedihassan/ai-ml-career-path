// Colour the puzzle code at build time, so the page needs no editor.
import path from 'node:path'
import { createMarkdownRenderer } from 'vitepress'
import { LEVELS, PUZZLES } from './puzzles.js'

export default {
  watch: ['./puzzles.js'],
  async load() {
    const { site } = globalThis.VITEPRESS_CONFIG
    const md = await createMarkdownRenderer(path.resolve(import.meta.dirname, '../../pages'), {}, site.base)
    return {
      levels: LEVELS,
      puzzles: PUZZLES.map((p) => ({ mode: 'python', ...p, html: md.render(`\`\`\`${p.mode || 'python'}\n${p.code}\n\`\`\``), why: md.renderInline(p.why) })),
    }
  },
}
