<script setup>
import { defineAsyncComponent } from 'vue'

const SPECIAL = {
  writing: defineAsyncComponent(() => import('./movies/Writing.vue')),
  ranking: defineAsyncComponent(() => import('./movies/Ranking.vue')),
  window: defineAsyncComponent(() => import('./movies/Window.vue')),
  batching: defineAsyncComponent(() => import('./movies/Batching.vue')),
}
const Flow = defineAsyncComponent(() => import('./movies/Flow.vue'))
defineProps({ name: String, title: String })
</script>

<template>
  <section class="demo movie-box" :aria-label="title">
    <p v-if="title" class="demo-title">{{ title }}</p>
    <component :is="SPECIAL[name] || Flow" :name="name" />
  </section>
</template>
