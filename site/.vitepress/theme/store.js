// Small wrapper: storage can be blocked or full, and the site must still work.
const PREFIX = 'career-path:'
const DEVICE = ['offline', 'focus']      // these describe one device, so they never travel
const listeners = []

export function read(key, fallback) {
  try {
    return JSON.parse(localStorage.getItem(PREFIX + key)) ?? fallback
  } catch {
    return fallback
  }
}

export function write(key, value) {
  try {
    localStorage.setItem(PREFIX + key, JSON.stringify(value))
  } catch {
    // Progress won't be remembered, but nothing else breaks.
  }
  if (!DEVICE.includes(key)) listeners.forEach((f) => f())
}
export const onWrite = (f) => listeners.push(f)

// All progress at once: to save a copy, to load one, and for the account.
export function readAll() {
  const all = {}
  try {
    for (const full of Object.keys(localStorage)) {
      const key = full.slice(PREFIX.length)
      if (!full.startsWith(PREFIX) || DEVICE.includes(key)) continue
      const value = read(key, null)
      if (value !== null) all[key] = value
    }
  } catch { /* storage is blocked */ }
  return all
}
export function replaceAll(next) {
  for (const key of Object.keys(readAll())) if (!(key in next)) localStorage.removeItem(PREFIX + key)
  for (const [key, value] of Object.entries(next)) localStorage.setItem(PREFIX + key, JSON.stringify(value))
}

export function download(name, type, text) {
  const a = document.createElement('a')
  a.href = URL.createObjectURL(new Blob([text], { type }))
  a.download = name
  a.click()
  setTimeout(() => URL.revokeObjectURL(a.href), 1000)
}
// The same file format as always: full names, with each value as text.
export const copyOf = (progress) => JSON.stringify(Object.fromEntries(Object.entries(progress).map(([k, v]) => [PREFIX + k, JSON.stringify(v)])), null, 1)
export function loadCopy(text) {
  const entries = Object.entries(JSON.parse(text)).filter(([k, v]) => k.startsWith(PREFIX) && typeof v === 'string')
  entries.forEach(([, v]) => JSON.parse(v))
  if (!entries.length) throw new Error('not a saved copy')
  entries.forEach(([k, v]) => localStorage.setItem(k, v))
  listeners.forEach((f) => f())
}
