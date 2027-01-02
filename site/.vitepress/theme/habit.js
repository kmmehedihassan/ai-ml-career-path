// Everything that helps people come back: practice days, spaced cards, daily tasks.
// It is kept in this browser, and account.js copies it for people who sign in.
import { computed, reactive } from 'vue'
import { data } from './content.data.js'
import { read, write } from './store.js'

const WAIT = [1, 3, 7, 14, 30, 60]       // days until a known card comes back
const DAY = 864e5

export const habit = reactive({
  ready: false,
  days: [],          // every day with any practice
  goal: 5,           // practice days wanted in any 7
  cards: {},         // question -> { box, due }
  today: {},         // { date, cards, step, note }
  notes: [],         // { date, text }
  plan: { after: '', time: '20:00' },
  weeks: [],         // finished weeks
  checks: {},        // page -> finished steps
  solved: 0,         // coding exercises
  finder: null,
  message: '',       // what Doel wants to say about the last thing you did
})

export const dayKey = (date = new Date()) =>
  [date.getFullYear(), date.getMonth() + 1, date.getDate()].map((n) => String(n).padStart(2, '0')).join('-')
// Noon avoids trouble when clocks change.
const shift = (key, days) => dayKey(new Date(new Date(`${key}T12:00`).getTime() + days * DAY))
const gap = (from, to) => Math.round((new Date(`${to}T12:00`) - new Date(`${from}T12:00`)) / DAY)

export const allWeeks = data.phases.flatMap((p) => p.weeks)

export function load() {
  Object.assign(habit, {
    days: read('habit:days', []),
    goal: read('habit:goal', 5),
    cards: read('habit:cards', {}),
    today: read('habit:today', {}),
    notes: read('habit:notes', []),
    plan: read('habit:plan', { after: '', time: '20:00' }),
    weeks: read('weeks', []),
    checks: Object.fromEntries(data.phases.map((p) => [p.weeks[0].page, read(`checks:${p.weeks[0].page}`, [])])),
    solved: data.exercises.filter((e) => read(`solved:${e.name}`, false)).length,
    finder: read('finder', null),
  })
  if (habit.today.date !== dayKey()) habit.today = { date: dayKey() }
  // Half of a week ticked on the phone and half on the laptop is a whole week.
  const full = allWeeks.filter((w) => !habit.weeks.includes(w.n) && w.steps.every((s) => hasStep(w, s))).map((w) => w.n)
  if (full.length) { habit.weeks = [...habit.weeks, ...full]; write('weeks', habit.weeks) }
  habit.ready = true
}

// Call this whenever somebody does something real. Returns true on the first one of the day.
export function practised(task) {
  load()
  const now = dayKey()
  const last = habit.days.at(-1)
  const first = last !== now
  if (first) {
    habit.days = [...habit.days, now]
    write('habit:days', habit.days)
    const away = last ? gap(last, now) : 0
    habit.message = !last ? 'Your first practice day! Look, a tiny mango tree.'
      : away > 3 ? 'You came back. That is the hardest part, and you just did it.'
        : 'A new leaf for today.'
  }
  if (task && !habit.today[task]) {
    habit.today = { ...habit.today, date: now, [task]: true }
    write('habit:today', habit.today)
  }
  return first
}

export function save(name) {
  write(`habit:${name}`, habit[name])
}

// A known card waits 3 days, then 7, 14, 30 and 60. A missed one comes back tomorrow.
export function grade(question, knew) {
  const box = knew ? Math.min((habit.cards[question]?.box ?? 0) + 1, WAIT.length - 1) : 0
  habit.cards = { ...habit.cards, [question]: { box, due: shift(dayKey(), knew ? WAIT[box] : 1) } }
  save('cards')
}

export const currentWeek = computed(() => {
  const f = habit.finder
  const from = f ? { none: 1, some: 5, job: 9, ml: f.goal === 'ai' ? 21 : 17 }[f.code] || 1 : 1
  return allWeeks.find((w) => w.n >= from && !habit.weeks.includes(w.n)) || allWeeks.at(-1)
})

const bank = data.topics.flatMap((t) => t.cards.map((c) => ({ ...c, topic: t.name })))
const TOPICS = [[5, ['Starter', 'Basics']], [8, ['Basics', 'Python and SQL']], [16, ['ML basics', 'Statistics']], [20, ['Deep learning']],
  [26, ['LLMs, RAG and agents']], [30, ['MLOps']], [36, ['Scenarios', 'LLMs, RAG and agents', 'ML basics']]]

// Cards that are due come first, then new ones that fit the current week.
export function pickCards(count = 3) {
  const now = dayKey()
  const due = bank.filter((c) => habit.cards[c.q] && habit.cards[c.q].due <= now)
    .sort((a, b) => habit.cards[a.q].due.localeCompare(habit.cards[b.q].due))
  const wanted = TOPICS.find(([until]) => currentWeek.value.n <= until)[1]
  const fresh = wanted.flatMap((name) => bank.filter((c) => c.topic === name && !habit.cards[c.q]))
  const more = bank.filter((c) => !habit.cards[c.q] && !wanted.includes(c.topic))
  return [...due, ...fresh, ...more].slice(0, count)
}
export const dueCount = computed(() => bank.filter((c) => habit.cards[c.q]?.due <= dayKey()).length)

export const lastSeven = computed(() => Array.from({ length: 7 }, (_, i) => {
  const key = shift(dayKey(), i - 6)
  return { key, name: new Date(`${key}T12:00`).toLocaleDateString('en', { weekday: 'short' }), done: habit.days.includes(key), today: i === 6 }
}))
export const recentDays = computed(() => lastSeven.value.filter((d) => d.done).length)

export const hasStep = (week, step) => (habit.checks[week.page] || []).includes(step.key)
export const nextStep = computed(() => currentWeek.value.steps.find((s) => !hasStep(currentWeek.value, s)))
// Tick or untick a step. A week is done when all its steps are.
export function markStep(week, step, done = true) {
  const rest = (habit.checks[week.page] || []).filter((k) => k !== step.key)
  habit.checks = { ...habit.checks, [week.page]: done ? [...rest, step.key] : rest }
  write(`checks:${week.page}`, habit.checks[week.page])
  const all = week.steps.every((s) => hasStep(week, s))
  if (all !== habit.weeks.includes(week.n)) {
    habit.weeks = all ? [...habit.weeks, week.n] : habit.weeks.filter((n) => n !== week.n)
    write('weeks', habit.weeks)
  }
  if (done) practised('step')
  if (done && all) habit.message = `Week ${week.n} is finished. That is a whole mango!`
}
export const finishStep = (step) => markStep(currentWeek.value, step)

// Which step of the plan is this page? Pages such as the quiz appear in many weeks, so those only count this week.
const TOOLS = /^\/(predict|play|quiz|prep|mock|sandbox|today)$/
export function stepOf(path) {
  const here = path.replace(/\/$/, '')
  const found = allWeeks.flatMap((week) => week.steps
    .map((step, i) => ({ week, step, i }))
    .filter(({ step }) => step.links.some((l) => l.href.split('#')[0].replace(/\/$/, '') === here)))
  const now = found.find((f) => f.week.n === currentWeek.value.n && !hasStep(f.week, f.step)) || found.find((f) => f.week.n === currentWeek.value.n)
  return now || (TOOLS.test(here) ? null : found.find((f) => !hasStep(f.week, f.step)) || found[0] || null)
}
