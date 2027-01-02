// Python runs here, away from the page, so an endless loop can be stopped.
import runner from './runner.py?raw'
import sandbox from './sandbox.py?raw'

const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/'
const say = (type, data) => postMessage({ type, ...data })
const quiet = { messageCallback: (text) => { if (text.startsWith('Loading ')) say('status', { text: text.slice(8) }) } }

const ready = (async () => {
  const { loadPyodide } = await import(/* @vite-ignore */ `${PYODIDE}pyodide.mjs`)
  return loadPyodide({ indexURL: PYODIDE, stdout: () => {}, stderr: () => {} })
})()

// Load each part only when it is needed, to keep the download small.
const loaded = {}
const part = (python, name, source) => (loaded[name] ??= python.runPython(source) ?? true)

const JOBS = {
  async tests(python, { name, code, test, helper }) {
    await python.loadPackage(['numpy', 'pytest'], quiet)
    part(python, 'runner', runner)
    say('started')
    return python.globals.get('run')(name, code, test, helper)
  },
  async python(python, { code, earlier, answers, seed, slowly, shell }) {
    await python.loadPackagesFromImports(`${code}\n${earlier}`, quiet)
    part(python, 'sandbox', sandbox)
    say('started')
    return python.globals.get('run_program')(code, earlier, JSON.stringify(answers), seed, (text) => say('text', { text }), Boolean(slowly), Boolean(shell))
  },
  async sql(python, { code }) {
    part(python, 'sandbox', sandbox)
    say('started')
    return python.globals.get('run_sql')(code)
  },
}

onmessage = async ({ data }) => {
  let python
  try {
    python = await ready
  } catch {
    return say('failed')
  }
  try {
    say('result', { result: JSON.parse(await JOBS[data.kind](python, data)) })
  } catch (error) {
    // A package that could not be fetched, or Python itself running out of memory.
    say('broken', { text: String(error).slice(-400) })
  }
}
