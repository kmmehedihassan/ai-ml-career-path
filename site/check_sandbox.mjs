// Run every "Try it" block and every sandbox example in the same Python the website uses.
import fs from 'node:fs'
import path from 'node:path'
import { loadPyodide, version } from 'pyodide'
import { EXAMPLES } from './.vitepress/theme/examples.js'
import { PUZZLES } from './.vitepress/theme/puzzles.js'

const site = import.meta.dirname
const theme = path.join(site, '.vitepress/theme')
const repo = path.dirname(site)
const problems = []

if (!fs.readFileSync(path.join(theme, 'python.worker.js'), 'utf8').includes(`/v${version}/`)) problems.push(`python.worker.js should use Pyodide ${version}`)

const packageCacheDir = path.join(site, 'node_modules/.cache/pyodide')
fs.mkdirSync(packageCacheDir, { recursive: true })
const python = await loadPyodide({ packageCacheDir, packageBaseUrl: `https://cdn.jsdelivr.net/pyodide/v${version}/full/`, stdout: () => {} })
python.runPython(fs.readFileSync(path.join(theme, 'sandbox.py'), 'utf8'))

async function run(code, earlier = '', answers = []) {
  await python.loadPackagesFromImports(`${code}\n${earlier}`, { messageCallback: () => {} })
  let printed = ''
  const result = JSON.parse(python.globals.get('run_program')(code, earlier, JSON.stringify(answers), 1, (text) => { printed += text }))
  return { ...result, printed }
}
const sql = (code) => JSON.parse(python.globals.get('run_sql')(code))

const isShell = (code) => code.startsWith('>>>')
const isCode = (line) => /^(>>>|\.\.\.)( |$)/.test(line)
const plain = (code) => code.split('\n').filter(isCode).map((l) => l.slice(4)).join('\n')
const lines = (text) => text.split('\n').filter((l) => l.trim()).join('\n')

let count = 0
for (const folder of ['lessons', 'theory', 'interview']) {
  for (const file of fs.readdirSync(path.join(repo, folder)).filter((f) => f.endsWith('.md')).sort()) {
    let earlier = ''
    for (const [, language, block] of fs.readFileSync(path.join(repo, folder, file), 'utf8').matchAll(/^```(python|sql)\n(.*?)^```/gms)) {
      count++
      const where = `${folder}/${file}: ${block.split('\n')[0]}`
      if (language === 'sql') {
        const { error } = sql(block)
        if (error) problems.push(`${where}\n${error.text}`)
        continue
      }
      const shell = isShell(block)
      const code = shell ? plain(block) : block
      const { error, needs_input, printed } = await run(code, shell ? earlier : '')
      const expected = lines(block.split('\n').filter((l) => !isCode(l)).join('\n'))
      if (error) problems.push(`${where}\n${error.text}`)
      else if (needs_input) problems.push(`${where}\nasks a question`)
      else if (shell && lines(printed) !== expected) problems.push(`${where}\nexpected:\n${expected}\nprinted:\n${lines(printed)}`)
      if (shell) earlier += `${code}\n`
    }
  }
}
for (const example of EXAMPLES) {
  count++
  const { error } = example.mode === 'sql' ? sql(example.code) : await run(example.code, '', ['30', '3', '1'])
  // One example is broken on purpose, for learners to repair.
  if (Boolean(error) !== (example.id === 'bug')) problems.push(`example ${example.id}: ${error?.text ?? 'should have a bug'}`)
}

for (const puzzle of PUZZLES) {
  count++
  let real
  if (puzzle.mode === 'sql') {
    const { error, tables } = sql(puzzle.code)
    real = error ? 'error' : tables[0].rows.map((row) => row.join(' | ')).join('\n')
  } else {
    const { error, printed } = await run(puzzle.code)
    real = error ? 'error' : printed.trim() || 'nothing'
  }
  if (real !== puzzle.options[0]) problems.push(`puzzle ${puzzle.id}: says ${puzzle.options[0]}, but it is ${real}`)
  if (new Set(puzzle.options).size !== 4) problems.push(`puzzle ${puzzle.id}: needs four different options`)
}

console.log(problems.length ? problems.join('\n\n') : `All ${count} code blocks, examples and puzzles run in the sandbox`)
process.exit(problems.length ? 1 : 0)
