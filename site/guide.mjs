// Turn a lesson into small parts for the website: read one, guess what the code prints, go on.
// On GitHub the same file stays a normal page.
const LESSON = /^(basics|lessons|theory)\/(bn\/)?\d/
const CHECK = /^## (Check yourself|নিজেকে যাচাই করুন)\n([\s\S]*?)<details>\s*<summary>(?:Answers|উত্তর)<\/summary>([\s\S]*?)<\/details>/m
// Code, and below it the text it prints.
const PRINTS = /(^```python(?: error)?\n[\s\S]*?^```\n)\n(?:(?:It prints|এটি ছাপবে):\n\n)?(^```text\n[\s\S]*?^```\n)/gm

const numbered = (s) => [...s.matchAll(/^\d+\. (.+)$/gm)].map((m) => m[1])
const plain = (s) => s.replace(/\[([^\]]+)\]\([^)]*\)/g, '$1').replace(/[*`_]/g, '').replace(/^[\d০-৯]+\. /, '').trim()
const pack = (x) => encodeURIComponent(JSON.stringify(x))

export const isLesson = (file) => LESSON.test(file)

// The questions at the end of a lesson, with their answers.
export function questions(text) {
  const found = text.match(CHECK)
  return found ? numbered(found[2]).map((q, i) => ({ q, a: numbered(found[3])[i] })) : []
}

export function guide(file, text) {
  if (!isLesson(file)) return text
  text = text.replace(CHECK, (_, title) => `## ${title}\n\n<SelfCheck />\n`).replace(PRINTS, '$1\n<Guess>\n\n$2\n</Guess>\n')
    .replace(/^(\*\*(?:Next|এরপর):\*\* .+)$/m, '<div class="next-line">\n\n$1\n\n</div>')
  // Split at the big headings, but not at a "## comment" inside code.
  const parts = [[]]
  let inCode = false
  for (const line of text.split('\n')) {
    if (/^\s*```/.test(line)) inCode = !inCode
    if (!inCode && line.startsWith('## ')) parts.push([])
    parts.at(-1).push(line)
  }
  const [intro, ...rest] = parts.map((p) => p.join('\n').trim())
  const titles = rest.map((p) => plain(p.split('\n')[0].slice(3)))
  return `${intro}\n\n<LessonStart titles="${pack(titles)}" />\n\n${rest.map((p, i) => `<Part :n="${i + 1}">\n\n${p}\n\n</Part>`).join('\n\n')}\n`
}
