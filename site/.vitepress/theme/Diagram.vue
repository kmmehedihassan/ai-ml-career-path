<script setup>
import { onMounted, ref, watch } from 'vue'
import { useData } from 'vitepress'

const props = defineProps({ code: String })
const { isDark } = useData()
const svg = ref('')
let count = 0

async function draw() {
  const { default: mermaid } = await import('mermaid')
  mermaid.initialize({ startOnLoad: false, theme: isDark.value ? 'dark' : 'neutral', fontFamily: 'Hind Siliguri, sans-serif' })
  await document.fonts.ready
  const id = `diagram-${Math.random().toString(36).slice(2)}-${count++}`
  svg.value = (await mermaid.render(id, decodeURIComponent(props.code))).svg
}

onMounted(draw)
watch(isDark, draw)
</script>

<template>
  <div class="diagram" v-html="svg" />
</template>
