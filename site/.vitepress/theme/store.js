// Small wrapper: storage can be blocked or full, and the site must still work.
const PREFIX = 'career-path:'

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
}
