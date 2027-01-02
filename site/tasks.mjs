// "### Your turn: ..." in a guide is a small task: starting code, a goal and an answer.
// The website turns it into an editor that checks itself. On GitHub it stays readable text.
const TASK = /^### (Your turn|আপনার পালা): (.+)\n([\s\S]*?)```(python|sql)\n([\s\S]*?)```\n+(?:It should print|যা ছাপার কথা):\n+```text\n([\s\S]*?)```\n+(<details><summary>(?:Show one answer|একটি উত্তর দেখুন)<\/summary>\n+```\4\n([\s\S]*?)```[\s\S]*?<\/details>)/gm

export function findTasks(text) {
  return [...text.matchAll(TASK)].map(([whole, label, title, , mode, starter, goal, more, answer]) => ({ whole, label, title, mode, starter, goal: goal.trimEnd(), more, answer }))
}

// What a run of the sandbox shows, as plain lines.
export const clean = (text) => text.split('\n').map((l) => l.trimEnd()).join('\n').trim()
export const sqlText = (tables) => tables.map((t) => [t.columns, ...t.rows].map((r) => r.map((v) => v ?? 'NULL').join(' | ')).join('\n')).join('\n\n')
