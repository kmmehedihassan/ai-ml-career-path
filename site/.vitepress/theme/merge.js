// Join the progress of two devices without losing anything.
//
// `base` is what both had the last time they talked, `mine` is this device and `theirs` is the account.
// What only one side changed is easy. This file is about what happens when both did.

// These belong together. Half of one and half of the other would make no sense.
const WHOLE = new Set(['sandbox:open', 'finder', 'habit:plan'])
const isObject = (x) => x !== null && typeof x === 'object' && !Array.isArray(x)

export function same(a, b) {
  if (a === b) return true
  if (Array.isArray(a)) return Array.isArray(b) && a.length === b.length && a.every((x, i) => same(x, b[i]))
  if (!isObject(a) || !isObject(b)) return false
  const keys = Object.keys(a)
  return keys.length === Object.keys(b).length && keys.every((k) => k in b && same(a[k], b[k]))
}

// Saved programs are the same file when their names match. Everything else is compared as it is.
const idOf = (x) => (isObject(x) ? (x.name ? `${x.mode}|${x.name}` : JSON.stringify(Object.entries(x).sort())) : `${typeof x}|${x}`)

// Ticked steps, practice days, notes: keep what either side added, and drop what either side removed.
function lists(base, mine, theirs) {
  const index = (list) => new Map((Array.isArray(list) ? list : []).map((x) => [idOf(x), x]))
  const [b, m, t] = [base, mine, theirs].map(index)
  const out = []
  for (const [id, item] of t) {
    if (!m.has(id)) {
      // I removed it, unless they have changed it since.
      if (!b.has(id) || !same(b.get(id), item)) out.push(item)
    } else if (same(m.get(id), item) || same(m.get(id), b.get(id))) out.push(item)
    else if (same(item, b.get(id))) out.push(m.get(id))
    else {
      // Both changed the same program, so keep both. The second part stops them from copying each other for ever.
      const already = theirs.some((x) => x !== item && x.code === m.get(id).code)
      out.push(already ? item : m.get(id))
      const spare = { ...item, name: `${item.name} (other device)` }
      if (!already && !t.has(idOf(spare))) out.push(spare)
    }
  }
  for (const [id, item] of m) if (!t.has(id) && (!b.has(id) || !same(b.get(id), item))) out.push(item)
  if (out.every((x) => typeof x === 'string' && /^\d{4}-\d\d-\d\d$/.test(x))) return out.sort()
  // Notes and interviews show the newest first.
  const time = (x) => x?.at ?? (x?.date ? Date.parse(x.date) : null)
  return out.length && out.every((x) => time(x) !== null) ? out.map((x, i) => [x, i]).sort((x, y) => time(y[0]) - time(x[0]) || x[1] - y[1]).map(([x]) => x) : out
}

function value(base, mine, theirs, first, key) {
  if (same(mine, theirs)) return mine
  if (!first) {
    if (same(mine, base)) return theirs
    if (same(theirs, base)) return mine
  }
  // One side removed it and the other side changed it. The change wins.
  if (mine === undefined) return theirs
  if (theirs === undefined) return mine
  if (Array.isArray(mine) && Array.isArray(theirs)) return lists(base, mine, theirs)
  if (isObject(mine) && isObject(theirs) && !WHOLE.has(key)) {
    // Yesterday's list of today is not interesting any more.
    if (mine.date && theirs.date && mine.date !== theirs.date) return mine.date > theirs.date ? mine : theirs
    // A question to repeat: show it at the earlier of the two days.
    if (mine.due && theirs.due) return mine.due <= theirs.due ? mine : theirs
    return objects(isObject(base) ? base : {}, mine, theirs, first)
  }
  if (typeof mine === 'boolean' && typeof theirs === 'boolean') return true      // solved somewhere is solved
  // On a new device the account knows better. Later, the device in your hand does.
  return first ? theirs : mine
}

function objects(base, mine, theirs, first) {
  const out = {}
  for (const key of new Set([...Object.keys(theirs), ...Object.keys(mine)])) {
    const v = value(base[key], mine[key], theirs[key], first && !(key in base), key)
    if (v !== undefined) out[key] = v
  }
  return out
}

// `base` is null the first time a device meets the account.
export const merge = (base, mine, theirs) => objects(base || {}, mine, theirs, !base)
