// One Python for the whole site: the exercises and the sandbox share it,
// so it is downloaded and started once.
let worker, job

function end(outcome) {
  const finished = job
  job = null
  clearTimeout(finished?.timer)
  finished?.resolve(outcome)
}

function start() {
  worker = new Worker(new URL('./python.worker.js', import.meta.url), { type: 'module' })
  worker.onmessage = ({ data }) => {
    if (!job) return
    if (data.type === 'status') job.onStatus?.(data.text)
    else if (data.type === 'text') job.onText?.(data.text)
    else if (data.type === 'result') end(data.result)
    else if (data.type === 'failed') stop('Python could not be downloaded. Check your connection and try again.')
    else if (data.type === 'broken') stop(`Python had to restart. Run it again. If it keeps happening, check your connection or use less data. (${data.text.trim().split('\n').at(-1)})`)
    else if (data.type === 'started') {
      job.onStarted?.()
      const seconds = job.limit
      job.timer = setTimeout(() => stop(`Stopped after ${seconds} seconds. Is there a loop that never ends? Check what makes your while loop finish.`), seconds * 1000)
    }
  }
  worker.onerror = () => stop('Python could not start in this browser. Try a newer browser, or run the code on a computer.')
}

// Resolves to the result, or to { stopped: 'why' }.
export function run(message, { limit = 20, ...listeners } = {}) {
  if (job) stop('Stopped, because another program started.')
  if (!worker) start()
  return new Promise((resolve) => {
    job = { resolve, limit, ...listeners }
    worker.postMessage(message)
  })
}

export function stop(why = 'Stopped.') {
  worker?.terminate()
  worker = null
  end({ stopped: why })
}
