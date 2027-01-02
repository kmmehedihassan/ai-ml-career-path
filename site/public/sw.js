// Lets the site open without internet. Pages come from the network first, so nobody sees an old one by accident.
const scope = new URL(self.registration.scope)

self.addEventListener('install', () => self.skipWaiting())
self.addEventListener('activate', (event) => event.waitUntil(self.clients.claim()))

async function keep(name, key, answer) {
  if (!answer.ok) return
  try {
    await (await caches.open(name)).put(key, answer)
  } catch { /* the device is full */ }
}
async function savedFirst(event, name) {
  const saved = await caches.match(event.request.url)
  if (saved) return saved
  const answer = await fetch(event.request)
  event.waitUntil(keep(name, event.request.url, answer.clone()))
  return answer
}
async function networkFirst(event, key) {
  const fresh = fetch(event.request)
  try {
    const slow = new Promise((_, no) => setTimeout(no, 6000))
    const answer = await Promise.race([fresh, slow])
    event.waitUntil(keep('site', key, answer.clone()))
    return answer
  } catch {
    const saved = await caches.match(key)
    if (saved) return saved
    return fresh.catch(() => (event.request.mode === 'navigate' ? missing() : Response.error()))
  }
}
const missing = () => new Response(`<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>No connection</title><body style="font:18px/1.6 sans-serif;max-width:32em;margin:15vh auto;padding:0 20px;color:#1c2540">
<h1>No connection</h1><p>This page isn't saved on your device yet. Pages you have opened before still work.</p>
<p><a href="${scope.pathname}today">Go to Today</a></p></body></html>`, { status: 503, headers: { 'Content-Type': 'text/html' } })

self.addEventListener('fetch', (event) => {
  const { request } = event
  const url = new URL(request.url)
  if (request.method !== 'GET' || request.headers.has('range')) return
  // Python has its version in the address, so a saved copy is never out of date.
  if (url.host === 'cdn.jsdelivr.net' && url.pathname.startsWith('/pyodide/v')) return event.respondWith(savedFirst(event, 'python'))
  if (url.origin !== scope.origin || !url.pathname.startsWith(scope.pathname) || url.pathname.endsWith('/offline.json')) return
  if (url.pathname.startsWith(`${scope.pathname}assets/`)) return event.respondWith(savedFirst(event, 'site'))
  event.respondWith(networkFirst(event, url.origin + url.pathname.replace(/(index)?\.html$/, '')))
})
