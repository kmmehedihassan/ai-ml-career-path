// A lesson shows one part at a time. Without JavaScript, or with "whole page", everything is visible.
import { computed, reactive } from 'vue'
import { read, write } from './store.js'

export const lesson = reactive({ path: '', titles: [], open: 0, whole: true, before: 0 })
export const finished = computed(() => !lesson.path || lesson.whole || lesson.open >= lesson.titles.length)
// Have you been through this lesson before? Then nothing is covered any more.
export const known = computed(() => lesson.whole || lesson.before >= lesson.titles.length)

// "/basics/bn/01-..." and "/basics/01-..." are the same lesson, so they share their progress.
export const sameLesson = (path) => path.replace('/bn/', '/')
const key = () => `lesson:${sameLesson(lesson.path)}`

export function startLesson(path, titles) {
  Object.assign(lesson, { path, titles })
  lesson.before = Math.min(read(key(), 0), titles.length)
  lesson.open = Math.max(1, lesson.before)
  lesson.whole = read('reading', 'parts') === 'whole'
}
export function leaveLesson(path) {
  if (lesson.path === path) Object.assign(lesson, { path: '', titles: [], open: 0, whole: true, before: 0 })
}
export function openPart(n, { remember = true } = {}) {
  if (n <= lesson.open) return
  lesson.open = Math.min(n, lesson.titles.length)
  if (remember && lesson.open > read(key(), 0)) write(key(), lesson.open)
}
export function setWhole(whole) {
  lesson.whole = whole
  write('reading', whole ? 'whole' : 'parts')
}
