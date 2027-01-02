// The code editor, used by the exercises and the sandbox.
import { basicSetup } from 'codemirror'
import { indentWithTab } from '@codemirror/commands'
import { python } from '@codemirror/lang-python'
import { sql, SQLite } from '@codemirror/lang-sql'
import { indentUnit, syntaxHighlighting } from '@codemirror/language'
import { EditorState, Prec, StateEffect, StateField } from '@codemirror/state'
import { Decoration, EditorView, keymap } from '@codemirror/view'
import { classHighlighter } from '@lezer/highlight'

const mark = StateEffect.define()
const markedLine = StateField.define({
  create: () => Decoration.none,
  update(lines, tr) {
    if (tr.docChanged) return Decoration.none
    for (const e of tr.effects) {
      if (e.is(mark)) lines = e.value ? Decoration.set([Decoration.line({ class: e.value.look }).range(tr.state.doc.line(e.value.line).from)]) : Decoration.none
    }
    return lines
  },
  provide: (field) => EditorView.decorations.from(field),
})

const TABLES = { employees: ['id', 'name', 'department', 'salary'], customers: ['id', 'name', 'city'], orders: ['id', 'customer_id', 'order_date', 'amount'] }
const LANGUAGES = { python, sql: () => sql({ dialect: SQLite, schema: TABLES, upperCaseKeywords: true }) }

export function createEditor(parent, { doc, language = 'python', label, onRun, onChange }) {
  const state = (text, kind) => EditorState.create({
    doc: text,
    extensions: [
      Prec.highest(keymap.of([{ key: 'Mod-Enter', run: () => { onRun(); return true } }])),
      basicSetup,
      keymap.of([indentWithTab]),
      indentUnit.of('    '),
      LANGUAGES[kind](),
      markedLine,
      innerWidth < 700 ? EditorView.lineWrapping : [],
      syntaxHighlighting(classHighlighter),
      EditorView.contentAttributes.of({ 'aria-label': label, autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false' }),
      EditorView.updateListener.of((u) => { if (u.docChanged) onChange(u.state.doc.toString()) }),
    ],
  })
  const view = new EditorView({ parent, state: state(doc, language) })
  return {
    text: () => view.state.doc.toString(),
    replace: (text) => view.dispatch({ changes: { from: 0, to: view.state.doc.length, insert: text }, selection: { anchor: 0 }, scrollIntoView: true }),
    open: (text, kind) => view.setState(state(text, kind)),
    type: (text) => { view.dispatch(view.state.replaceSelection(text)); view.focus() },
    // Red for a mistake, yellow for the line that runs next.
    markLine(number, look = 'cm-wrong') {
      const line = number && number <= view.state.doc.lines ? number : null
      view.dispatch({ effects: [mark.of(line && { line, look }), ...(line ? [EditorView.scrollIntoView(view.state.doc.line(line).from, { y: 'nearest' })] : [])] })
    },
    destroy: () => view.destroy(),
  }
}
