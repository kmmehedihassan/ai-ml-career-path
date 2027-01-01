<script setup>
import { withBase } from 'vitepress'
import { data } from './content.data.js'
import Fig from './Fig.vue'

defineProps({ folder: String })
</script>

<template>
  <ol class="gallery">
    <li v-for="(card, i) in data.cards[folder]" :key="card.link">
      <a :href="withBase(card.link)">
        <span class="gallery-picture"><Fig :name="card.figure" :ratio="card.ratio" alt="" /></span>
        <strong>{{ i + 1 }}. {{ card.title }}</strong>
        <span>{{ card.line }}</span>
        <span class="gallery-meta">{{ card.level[0].toUpperCase() + card.level.slice(1) }}, {{ card.minutes }} minutes</span>
      </a>
    </li>
  </ol>
</template>
