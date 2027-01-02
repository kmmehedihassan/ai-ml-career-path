<script setup>
import DefaultTheme from 'vitepress/theme-without-fonts'
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'
import { account } from './account.js'
import AccountButton from './AccountButton.vue'
import CodeDrawer from './CodeDrawer.vue'
import Doel from './Doel.vue'
import Focus from './Focus.vue'
import StepBar from './StepBar.vue'

const { page, frontmatter } = useData()
const report = computed(() => 'https://github.com/kmmehedihassan/ai-ml-career-path/issues/new?' + new URLSearchParams({ template: 'confusing.md', title: `Unclear: ${page.value.title}` }))
</script>

<template>
  <DefaultTheme.Layout>
    <template #doc-before><StepBar /></template>
    <template #doc-footer-before><StepBar end /></template>
    <template #doc-after>
      <p v-if="page.relativePath" class="unclear">Something unclear on this page? <a :href="report" target="_blank" rel="noopener">Tell us which part</a>. বাংলাতেও লিখতে পারেন। You need a free GitHub account.</p>
    </template>
    <template #nav-bar-content-after><AccountButton /></template>
    <template #layout-bottom>
      <p v-if="account.news" class="news" role="status">You did something on another device. <button type="button" onclick="location.reload()">Show it here</button></p>
      <template v-if="!frontmatter.plain"><CodeDrawer /><Focus /></template>
    </template>
    <template #not-found>
      <div class="home lost">
        <Doel mood="think" :size="150" />
        <h1>This page flew away</h1>
        <p>The link may be old. Try the search at the top, or go back to <a :href="withBase('/')">the start</a>.</p>
      </div>
    </template>
  </DefaultTheme.Layout>
</template>
