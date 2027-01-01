// Python runs here, away from the page, so an endless loop can be stopped.
import runner from './runner.py?raw'

const PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v314.0.8/full/'

const ready = (async () => {
  const { loadPyodide } = await import(/* @vite-ignore */ `${PYODIDE}pyodide.mjs`)
  const python = await loadPyodide({ indexURL: PYODIDE, stdout: () => {}, stderr: () => {} })
  await python.loadPackage(['numpy', 'pytest'], { messageCallback: () => {} })
  python.runPython(runner)
  return python
})()

ready.then(() => postMessage({ type: 'ready' }), (error) => postMessage({ type: 'failed', message: String(error) }))

onmessage = async ({ data }) => {
  const python = await ready
  postMessage({ type: 'started' })
  try {
    const result = python.globals.get('run')(data.name, data.code, data.test, data.helper)
    postMessage({ type: 'result', ...JSON.parse(result) })
  } catch (error) {
    postMessage({ type: 'result', tests: [], printed: '', error: String(error).slice(-800) })
  }
}
