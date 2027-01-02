// The thinking behind the CV page. No Vue in here, so check_cv.mjs can test it.

// Where each skill is taught on this site, and how to ask somebody about it.
export const SKILLS = {
  'Agents': ['An agent that uses tools', '/lessons/11-agents'],
  'Production experience': ['Something that runs for real users', '/basics/21-going-live'],
  'APIs and backend': ['An API that other programs call', '/basics/18-a-solid-api'],
  'Python': ['A project in Python, with tests', '/basics/'],
  'Watching it in production': ['Logs, traces and alerts', '/lessons/15-planning-and-tracing'],
  'Clear writing and speaking': ['Something you wrote that helped people', '/career/cv-works#work-8-something-useful-in-public'],
  'Evaluation': ['A test set with scores', '/lessons/10-llm-evaluation'],
  'Tool calling or MCP': ['A model that calls your functions', '/lessons/18-mcp'],
  'TypeScript or JavaScript': ['A web page that you built', '/basics/22-a-page-for-your-model'],
  'React or front end': ['A web page that you built', '/basics/22-a-page-for-your-model'],
  'RAG or retrieval': ['Answers from your own documents', '/lessons/09-rag'],
  'Prompting or context engineering': ['Prompts that you tested and improved', '/lessons/16-context-engineering'],
  'Working directly with customers': ['Work for a real person or business', '/career/cv-works#work-6-one-real-customer'],
  'Cost and speed': ['A system you made cheaper or faster', '/theory/13-how-an-llm-is-served'],
  'Cloud': ['Something online, on AWS, Google Cloud or Azure', '/basics/21-going-live'],
  'PyTorch or TensorFlow': ['A network that you trained', '/basics/16-pytorch'],
  'Fine-tuning': ['A model that you adapted to a task', '/theory/12-how-an-llm-is-made'],
  'Docker or Kubernetes': ['A project in a container', '/basics/19-docker'],
  'Vector databases or embeddings': ['Search by meaning', '/theory/11-embeddings'],
  'Guardrails and safety': ['Limits that are enforced in code', '/lessons/15-planning-and-tracing'],
  'SQL': ['Questions answered with SQL', '/basics/11-sql'],
  'Tests and CI/CD': ['Tests that run on every push', '/basics/18-a-solid-api'],
  'LangChain or LangGraph': ['A project with one of them', '/lessons/11-agents'],
  'AI coding tools': ['Code written with an assistant, and checked by you', '/lessons/20-ai-coding-tools'],
}

// The order is the order to do them in. `needs`: it builds on one of these.
export const WORKS = [
  { n: 1, title: 'An assistant that can prove its answers', time: '2 weeks', proves: ['Evaluation', 'RAG or retrieval', 'Prompting or context engineering', 'Vector databases or embeddings', 'Python'] },
  { n: 2, title: 'An agent with a brake', time: '2 weeks', proves: ['Agents', 'Tool calling or MCP', 'Guardrails and safety', 'Prompting or context engineering', 'Python'] },
  { n: 7, title: 'A small model that beats a big prompt', time: '2 weeks', proves: ['PyTorch or TensorFlow', 'Fine-tuning', 'Evaluation', 'Python'] },
  { n: 3, title: 'A service that stays up', time: '1 week', needs: [1, 2, 7], proves: ['Production experience', 'APIs and backend', 'Watching it in production', 'Docker or Kubernetes', 'Tests and CI/CD', 'Cloud', 'Python'] },
  { n: 4, title: 'A page that people can use', time: '3 to 5 days', needs: [1, 2, 7], proves: ['TypeScript or JavaScript', 'React or front end'] },
  { n: 5, title: 'Half the cost, the same quality', time: '1 week', needs: [1, 2], proves: ['Cost and speed', 'Evaluation'] },
  { n: 6, title: 'One real customer', time: '2 to 4 weeks', proves: ['Working directly with customers', 'Clear writing and speaking'] },
  { n: 8, title: 'Something useful in public', time: '1 week', proves: ['Clear writing and speaking'] },
]
const slug = (s) => s.toLowerCase().replace(/[^a-z0-9 -]/g, '').replace(/ /g, '-')
export const workLink = (w) => `/career/cv-works#work-${w.n}-${slug(w.title)}`

export const mostAsked = (shares, count = 13) => Object.entries(shares).sort((a, b) => b[1] - a[1]).slice(0, count).map(([name]) => name)

// Choose up to three works. Each time, take the one that adds most of what job posts ask for.
export function chooseWorks(shares, names, levels) {
  const shown = new Set(names.filter((n) => levels[n] === 2))
  const hasBase = ['Agents', 'RAG or retrieval', 'PyTorch or TensorFlow', 'Fine-tuning'].some((n) => levels[n] === 2)
  const picked = []
  while (picked.length < 3) {
    const open = WORKS.filter((w) => !picked.some((p) => p.n === w.n) && (!w.needs || hasBase || picked.some((p) => w.needs.includes(p.n))))
      .map((w) => ({ ...w, adds: w.proves.filter((n) => names.includes(n) && !shown.has(n)) }))
      .map((w) => ({ ...w, worth: w.adds.reduce((sum, n) => sum + shares[n], 0) }))
      .filter((w) => w.worth > 0).sort((a, b) => b.worth - a.worth)
    if (!open.length) break
    picked.push(open[0])
    open[0].adds.forEach((n) => shown.add(n))
  }
  const order = WORKS.map((w) => w.n)
  return picked.sort((a, b) => order.indexOf(a.n) - order.indexOf(b.n))
}

const WEAK = /^(i|my|we|responsible|worked|working|helped|helping|assisted|involved|participated|familiar|experienced?|knowledge|tasked|duties|exposure|used|did|made|various|learned)\b/i
const EMPTY = ['passionate', 'hardworking', 'hard-working', 'motivated', 'dynamic', 'cutting-edge', 'state-of-the-art', 'innovative', 'seamless', 'seamlessly', 'robust', 'various', 'several', 'successfully', 'leveraged', 'leveraging', 'utilized', 'utilizing', 'efficiently', 'world-class', 'expert', 'significantly', 'greatly']
// Numbers that belong to a name or a date don't measure anything: GPT-5, Python 3.12, 2026, top-5, v2.
const NAMES = /\b(?:19|20)\d\d\b|\b(?:gpt|claude|llama|gemini|qwen|python|top|recall|precision|version|week|phase|yolo|bert|t)[-@ ]?v?\d+(?:\.\d+)*\w*|\b[a-z]+-?\d+(?:\.\d+)*\b|@\d+|\bv\d+(?:\.\d+)*/gi

// Look at one line of a CV. Each answer is { ok, title, tip }.
export function checkLine(text) {
  const line = text.trim().replace(/^[-•*]\s*/, '')
  if (!line) return []
  const words = line.split(/\s+/).length
  const first = line.match(/^[\w'-]+/)?.[0] || ''
  const numbers = line.replace(NAMES, ' ').match(/\d[\d,.]*/g) || []
  const empty = EMPTY.filter((w) => new RegExp(`(^|[^\\w-])${w}($|[^\\w-])`, 'i').test(line))
  const gaps = line.match(/\[[^\]]*\]/g) || []
  const list = [
    { title: 'Starts with what you did', ok: /^[A-Z]/i.test(first) && !WEAK.test(line), tip: `Don't start with "${first}". Start with a strong verb: Built, Cut, Measured, Found, Fixed, Shipped.` },
    { title: 'Has a number that you measured', ok: numbers.length > 0, tip: 'How many pages, users, questions or minutes? Years and version numbers don\'t count.' },
    { title: 'Compares before and after', ok: /\bfrom\b.+\bto\b.*\d|\b(against|versus|vs\.?|compared|instead of|than|by)\b.*\d|\d.*\b(against|versus|vs\.?|compared|instead of|down from|up from)\b/i.test(line) && numbers.length > 0, tip: '"71% correct" says little alone. "From 58% to 71%" says that you made a difference.' },
    { title: 'Says how', ok: /\b(by|with|using|through|after|via|in code)\b|;/i.test(line), tip: 'Name the one decision that made the difference: "by splitting the text at headings".' },
    { title: 'Says for whom or what', ok: /\b(for|used by|users?|customers?|students?|teams?|shops?|clinics?|people|staff|company|over)\b/i.test(line), tip: 'Who uses it, or what is it about? "For a clinic in Sylhet" makes it real.' },
    { title: 'Has the right length', ok: words >= 10 && words <= 35, tip: words < 10 ? `Only ${words} words. Say what, how and with which result.` : `${words} words. Cut it to 35, or make two lines.` },
  ]
  if (empty.length) list.push({ title: 'Has no empty words', ok: false, tip: `Delete ${empty.map((w) => `"${w}"`).join(', ')}. Anybody can write that.` })
  if (gaps.length) list.push({ title: 'Is filled in', ok: false, tip: `Replace ${gaps.join(', ')} with your own facts.` })
  return list
}

// Which skills does a text name, and with which words?
export function findSkills(text, patterns) {
  const found = {}
  for (const [name, pattern] of Object.entries(patterns)) {
    const m = new RegExp(pattern, 'i').exec(text)
    if (!m) continue
    // About 45 letters on each side, without cutting a word in half.
    const end = m.index + m[0].length
    const from = m.index > 45 ? m.index - 45 + text.slice(m.index - 45, m.index).search(/\s|$/) : 0
    const to = text.length - end > 45 ? end + Math.max(0, text.slice(end, end + 45).search(/\s\S*$/)) : text.length
    found[name] = { word: m[0], around: [text.slice(from, m.index), m[0], text.slice(m.index + m[0].length, to)].map((s) => s.replace(/\s+/g, ' ')), cut: [from > 0, to < text.length] }
  }
  return found
}

const YEARS = /(\d{1,2})\s*(?:\+|plus)?\s*(?:(?:-|–|—|to)\s*\d{1,2}\s*\+?)?\s*(?:years|yrs)/gi
const PLACE = /[^.\n]{0,80}\b(?:visa|sponsor\w*|work authori[sz]ation|authori[sz]ed to work|right to work|must (?:be |live |reside )+\w*\s?(?:in|based|located)|(?:us|uk|eu|canada)[- ](?:only|based)|based in|on-?site|relocat\w*)\b[^.\n]{0,80}/i

export function readPost(post, cv, patterns, levels) {
  const asked = findSkills(post, patterns)
  const onCv = cv.trim() ? findSkills(cv, patterns) : null
  const years = [...post.matchAll(YEARS)].map((m) => +m[1]).filter((n) => n > 0 && n <= 15)
  const groups = { say: [], ready: [], prove: [], missing: [] }
  for (const [name, where] of Object.entries(asked)) {
    const level = levels[name] ?? 0
    const item = { name, ...where }
    if (level === 2 && onCv && !onCv[name]) groups.say.push(item)
    else if (level === 2 || (onCv?.[name] && level !== 1)) groups.ready.push(item)
    else if (level === 1) groups.prove.push(item)
    else groups.missing.push(item)
  }
  return { groups, count: Object.keys(asked).length, years: years.length ? Math.max(...years) : null, place: post.match(PLACE)?.[0].trim() || null }
}
