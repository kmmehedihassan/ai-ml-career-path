// Lets any page hand some code to the sandbox.
import { shallowRef } from 'vue'

export const request = shallowRef(null)   // { mode, code, earlier, from }

// ">>> x = 1" is how the Python shell writes it. Keep the code, drop the answers.
const isShell = (code) => code.startsWith('>>>')
const plain = (code) => code.split('\n').filter((l) => /^(>>>|\.\.\.)( |$)/.test(l)).map((l) => l.slice(4)).join('\n')

// The code of one block, with the earlier blocks it depends on.
export function fromPage(button) {
  const mode = button.dataset.lang
  const blocks = [...document.querySelectorAll(`.try-code[data-lang="${mode}"]`)]
  const textOf = (b) => b.parentElement.querySelector('pre code').textContent.trimEnd()
  const code = textOf(button)
  if (!isShell(code)) return { mode, code: `${code}\n`, earlier: '' }
  const earlier = blocks.slice(0, blocks.indexOf(button)).map(textOf).filter(isShell).map(plain).join('\n')
  return { mode, code: `${plain(code)}\n`, earlier, shell: true }
}

// A program can travel inside a link. The part after # never reaches a server.
export function toLink(mode, code) {
  const bytes = new TextEncoder().encode(code)
  const text = btoa(Array.from(bytes, (b) => String.fromCharCode(b)).join(''))
  return `#${mode}=${text.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '')}`
}
export function fromLink(hash) {
  const [, mode, text] = hash.match(/^#(python|sql)=([\w-]+)$/) || []
  if (!mode) return null
  try {
    const bytes = Uint8Array.from(atob(text.replace(/-/g, '+').replace(/_/g, '/')), (c) => c.charCodeAt(0))
    return { mode, code: new TextDecoder('utf-8', { fatal: true }).decode(bytes) }
  } catch {
    return null
  }
}
