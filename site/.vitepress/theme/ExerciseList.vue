<script setup>
import { onMounted, ref } from 'vue'
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import { read } from './store.js'

const solved = ref([])
onMounted(() => { solved.value = data.exercises.filter((e) => read(`solved:${e.name}`, false)).map((e) => e.name) })
</script>

<template>
  <p v-if="solved.length"><strong>{{ solved.length }} of {{ data.exercises.length }} solved.</strong> Saved in this browser.</p>
  <ol class="exercise-list">
    <li v-for="e in data.exercises" :key="e.name">
      <a :href="withBase(e.link)">
        <span :class="['box', { done: solved.includes(e.name) }]">{{ +e.n }}</span>
        <span><strong>{{ e.title }}</strong><span>{{ e.learn }}</span></span>
        <span class="exercise-level">{{ solved.includes(e.name) ? 'Solved' : e.level[0].toUpperCase() + e.level.slice(1) }}</span>
      </a>
    </li>
  </ol>
</template>
