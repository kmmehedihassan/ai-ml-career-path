import DefaultTheme from 'vitepress/theme-without-fonts'
import { nextTick, onMounted, watch } from 'vue'
import { useRoute } from 'vitepress'
import '@fontsource/hind-siliguri/400.css'
import '@fontsource/hind-siliguri/600.css'
import '@fontsource/baloo-da-2/600.css'
import '@fontsource/baloo-da-2/700.css'
import './style.css'
import Diagram from './Diagram.vue'
import Home from './Home.vue'
import Quiz from './Quiz.vue'
import { read, write } from './store.js'

// Checklists on any page can be ticked, and are remembered in this browser.
function restoreChecklists(path) {
  const boxes = [...document.querySelectorAll('.vp-doc .task-list-item-checkbox')]
  if (!boxes.length) return
  const key = `checks:${path}`
  const done = new Set(read(key, []))
  for (const box of boxes) {
    const name = box.parentElement.textContent.trim()
    box.checked = done.has(name)
    box.onchange = () => {
      box.checked ? done.add(name) : done.delete(name)
      write(key, [...done])
    }
  }
}

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    app.component('Diagram', Diagram).component('Home', Home).component('Quiz', Quiz)
  },
  setup() {
    const route = useRoute()
    const run = () => nextTick(() => restoreChecklists(route.data.relativePath))
    onMounted(run)
    watch(() => route.path, run)
  },
}
