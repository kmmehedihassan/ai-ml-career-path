<script setup>
import { defineAsyncComponent } from 'vue'

const demos = {
  'learning-rate': defineAsyncComponent(() => import('./demos/LearningRate.vue')),
  overfitting: defineAsyncComponent(() => import('./demos/Overfitting.vue')),
  threshold: defineAsyncComponent(() => import('./demos/Threshold.vue')),
  temperature: defineAsyncComponent(() => import('./demos/Temperature.vue')),
  'k-means': defineAsyncComponent(() => import('./demos/KMeans.vue')),
  'rare-disease': defineAsyncComponent(() => import('./demos/RareDisease.vue')),
  attention: defineAsyncComponent(() => import('./demos/Attention.vue')),
}
defineProps({ name: String, title: String })
</script>

<template>
  <section class="demo" :aria-label="title">
    <p v-if="title" class="demo-title">{{ title }}</p>
    <component :is="demos[name]" />
  </section>
</template>
