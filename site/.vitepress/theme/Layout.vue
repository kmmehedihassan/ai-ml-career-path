<script setup>
import DefaultTheme from 'vitepress/theme-without-fonts'
import { withBase } from 'vitepress'
import CodeDrawer from './CodeDrawer.vue'
import Doel from './Doel.vue'
import Focus from './Focus.vue'
</script>

<template>
  <DefaultTheme.Layout>
    <template #layout-bottom><CodeDrawer /><Focus /></template>
    <template #not-found>
      <div class="home lost">
        <Doel mood="think" :size="150" />
        <h1>This page flew away</h1>
        <p>The link may be old. Try the search at the top, or go back to <a :href="withBase('/')">the start</a>.</p>
      </div>
    </template>
  </DefaultTheme.Layout>
</template>
