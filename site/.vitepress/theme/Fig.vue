<script setup>
import { withBase } from 'vitepress'

defineProps({ name: String, alt: String, ratio: [String, Number] })
</script>

<template>
  <span class="fig" :style="{ aspectRatio: ratio }">
    <img class="only-light" :src="withBase(`/figures/${name}.svg`)" :alt="alt" loading="lazy">
    <img class="only-dark" :src="withBase(`/figures/${name}-dark.svg`)" :alt="alt" loading="lazy">
  </span>
</template>
