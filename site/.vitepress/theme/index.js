import DefaultTheme from 'vitepress/theme-without-fonts'
import { nextTick, onMounted, watch } from 'vue'
import { defineClientComponent, useRoute } from 'vitepress'
import '@fontsource/hind-siliguri/400.css'
import '@fontsource/hind-siliguri/600.css'
import '@fontsource/baloo-da-2/600.css'
import '@fontsource/baloo-da-2/700.css'
import './style.css'
import Account from './Account.vue'
import Cv from './Cv.vue'
import Diagram from './Diagram.vue'
import ExerciseList from './ExerciseList.vue'
import Fig from './Fig.vue'
import Finder from './Finder.vue'
import Gallery from './Gallery.vue'
import Guess from './Guess.vue'
import Home from './Home.vue'
import Layout from './Layout.vue'
import LessonStart from './LessonStart.vue'
import Mock from './Mock.vue'
import Movie from './Movie.vue'
import Offline from './Offline.vue'
import Part from './Part.vue'
import Play from './Play.vue'
import Predict from './Predict.vue'
import Prep from './Prep.vue'
import Quiz from './Quiz.vue'
import SelfCheck from './SelfCheck.vue'
import Task from './Task.vue'
import Today from './Today.vue'
import Week from './Week.vue'
import WithAccount from './WithAccount.vue'
import { account, startAccount, watchAccount } from './account.js'
import { load, practised } from './habit.js'
import { startOffline } from './offline.js'
import { read, write } from './store.js'

function headingBefore(element) {
  const before = [...document.querySelectorAll('.vp-doc h2[id]')].filter(
    (h) => h.compareDocumentPosition(element) & Node.DOCUMENT_POSITION_FOLLOWING)
  return before.at(-1)?.id || ''
}

// Checklists on any page can be ticked, and are remembered in this browser.
function restoreChecklists(path) {
  const boxes = [...document.querySelectorAll('.vp-doc .task-list-item-checkbox')]
  if (!boxes.length) return
  const key = `checks:${path}`
  const done = new Set(read(key, []))
  for (const box of boxes) {
    // The same step can appear in two weeks, so remember its heading too.
    const name = `${headingBefore(box)}|${box.parentElement.textContent.trim()}`
    box.checked = done.has(name)
    box.onchange = () => {
      box.checked ? done.add(name) : done.delete(name)
      write(key, [...done])
      if (box.checked) practised('step')
    }
  }
}

// The editor is large, so only pages that need it load it, and only in a browser.
const Exercise = defineClientComponent(() => import('./Exercise.vue'))
const Sandbox = defineClientComponent(() => import('./Sandbox.vue'))

export default {
  extends: DefaultTheme,
  Layout,
  enhanceApp({ app }) {
    for (const [name, component] of Object.entries({ Account, Cv, Diagram, Exercise, ExerciseList, Fig, Finder, Gallery, Guess, Home, LessonStart, Mock, Movie, Offline, Part, Play, Predict, Prep, Quiz, Sandbox, SelfCheck, Task, Today, Week, WithAccount })) app.component(name, component)
    if (!import.meta.env.SSR) startAccount()
  },
  setup() {
    const route = useRoute()
    const run = () => nextTick(() => restoreChecklists(route.data.relativePath))
    onMounted(() => {
      load(); run(); startOffline(); watchAccount()
      // Another tab ticked something. Without this, a tick here would undo it.
      addEventListener('storage', (e) => { if (e.key?.startsWith('career-path:')) { load(); run() } })
    })
    watch(() => route.path, () => {
      // A new page is a good moment to show what came from another device.
      if (account.news) location.reload()
      else run()
    })
  },
}
