// Test how progress from two devices is joined: node check_account.mjs
import assert from 'node:assert/strict'
import { merge, same } from './.vitepress/theme/merge.js'

const is = (got, want, why) => assert.deepEqual(got, want, why)
const page = 'checks:roadmap/phase-1.md'

// Steps ticked and unticked on two devices.
is(merge({ [page]: ['a', 'b'] }, { [page]: ['a', 'b', 'c'] }, { [page]: ['a', 'b', 'd'] })[page].sort(), ['a', 'b', 'c', 'd'])
is(merge({ [page]: ['a', 'b'] }, { [page]: ['a'] }, { [page]: ['a', 'b', 'd'] })[page], ['a', 'd'], 'unticked here, ticked there')
// Practice days stay in order, because the last one is used to see if today counts.
is(merge({ 'habit:days': ['2027-01-01'] }, { 'habit:days': ['2027-01-01', '2027-01-03'] }, { 'habit:days': ['2027-01-01', '2027-01-02'] })['habit:days'], ['2027-01-01', '2027-01-02', '2027-01-03'])
// Notes: newest first.
const note = (date, text) => ({ date, text })
is(merge({ 'habit:notes': [note('2027-01-01', 'x')] }, { 'habit:notes': [note('2027-01-03', 'z'), note('2027-01-01', 'x')] }, { 'habit:notes': [note('2027-01-02', 'y'), note('2027-01-01', 'x')] })['habit:notes'].map((n) => n.text), ['z', 'y', 'x'])
// Solved on one device is solved.
is(merge(null, { 'solved:ex01': true }, { 'solved:ex01': false, 'solved:ex02': true }), { 'solved:ex01': true, 'solved:ex02': true })
// A question missed on the phone comes back soon, whatever the laptop thinks, and box and day stay together.
const card = (box, due) => ({ box, due })
is(merge({ 'habit:cards': {} }, { 'habit:cards': { q: card(3, '2027-01-20') } }, { 'habit:cards': { q: card(0, '2027-01-04') } })['habit:cards'].q, card(0, '2027-01-04'))
// Today's tasks: the same day is joined, and an older day loses.
is(merge(null, { 'habit:today': { date: '2027-01-02', cards: true } }, { 'habit:today': { date: '2027-01-02', note: true } })['habit:today'], { date: '2027-01-02', note: true, cards: true })
is(merge(null, { 'habit:today': { date: '2027-01-01', cards: true } }, { 'habit:today': { date: '2027-01-02' } })['habit:today'], { date: '2027-01-02' })
// Code: a new device takes the account's. Later, the last one to save wins.
is(merge(null, { 'code:ex01': 'starter' }, { 'code:ex01': 'finished' })['code:ex01'], 'finished')
is(merge({ 'code:ex01': 'old' }, { 'code:ex01': 'here' }, { 'code:ex01': 'there' })['code:ex01'], 'here')
is(merge({ 'code:ex01': 'old' }, { 'code:ex01': 'old' }, { 'code:ex01': 'there' })['code:ex01'], 'there')
// Two answers that belong together are never mixed.
is(merge({ finder: { code: 'none', goal: 'ai', hours: 5 } }, { finder: { code: 'some', goal: 'ai', hours: 5 } }, { finder: { code: 'none', goal: 'ml', hours: 10 } }).finder, { code: 'some', goal: 'ai', hours: 5 })
// Something deleted stays deleted, but not if the other side kept working on it.
is(merge({ a: 1, b: 1 }, { b: 1 }, { a: 1, b: 2 }), { b: 2 })
is(merge({ a: 1 }, {}, { a: 2 }), { a: 2 })

// The same program changed on both devices: both versions survive, and the devices agree after that.
const file = (name, code) => ({ name, mode: 'python', code })
{
  const base = { 'sandbox:files': [file('game', 'v1')] }
  const phone = { 'sandbox:files': [file('game', 'phone')] }, laptop = { 'sandbox:files': [file('game', 'laptop')] }
  const cloud = merge(base, laptop, phone)
  const codes = (x) => x['sandbox:files'].map((f) => f.code).sort()
  is(codes(cloud), ['laptop', 'phone'])
  const after = merge(base, phone, cloud)
  assert.ok(same(after, cloud), 'the phone takes what the laptop decided')
}

// Two devices do thousands of random things and sync at random moments. In the end both are equal,
// and nothing that was ticked and never unticked is missing.
let seed = 7
const random = (n) => { seed = (seed * 48271) % 2147483647; return seed % n }
for (let round = 0; round < 400; round++) {
  let cloud = {}
  const devices = [0, 1, 2].map(() => ({ base: null, data: {} }))
  const added = new Set(), removed = new Set(), days = new Set()
  const sync = (d) => { cloud = merge(d.base, d.data, cloud); d.data = structuredClone(cloud); d.base = structuredClone(cloud) }
  for (let i = 0; i < 40; i++) {
    const d = devices[random(3)]
    const list = d.data[page] || []
    const what = random(10)
    if (what < 4) { const s = `s${random(25)}`; if (!list.includes(s)) { d.data[page] = [...list, s]; added.add(s) } }
    else if (what === 4 && list.length) { const s = list[random(list.length)]; d.data[page] = list.filter((x) => x !== s); removed.add(s) }
    else if (what === 5) { const day = `2027-01-${String(10 + random(20))}`; days.add(day); d.data['habit:days'] = [...new Set([...(d.data['habit:days'] || []), day])].sort() }
    else if (what === 6) d.data['habit:cards'] = { ...d.data['habit:cards'], [`q${random(5)}`]: card(random(5), `2027-02-${10 + random(18)}`) }
    else sync(d)
  }
  for (let i = 0; i < 2; i++) devices.forEach(sync)
  devices.forEach((d) => assert.ok(same(d.data, cloud), `round ${round}: the devices disagree`))
  for (const s of added) if (!removed.has(s)) assert.ok(cloud[page].includes(s), `round ${round}: lost ${s}`)
  is(cloud['habit:days'] || [], [...days].sort(), `round ${round}: lost a day`)
}
console.log('OK: two devices always agree in the end, and no tick, day or program is lost')
