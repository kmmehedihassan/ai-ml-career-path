<script setup>
// One step: what to do, how to do it, and when it is done.
import { computed } from 'vue'
import { withBase } from 'vitepress'
import KindIcon from './KindIcon.vue'

const props = defineProps({ step: Object, done: Boolean, first: Boolean })
defineEmits(['tick'])
const verb = (href) => (/^\/(basics|lessons|theory)\/\d/.test(href) ? 'Open the lesson' : /^\/exercises\/\d/.test(href) ? 'Open the exercise' : 'Open it')
const buttons = computed(() => (props.step.links.length === 1
  ? [{ href: props.step.links[0].href, text: verb(props.step.links[0].href) }]
  : props.step.links.map((l) => ({ href: l.href, text: l.text.replace(/^(\d+): (.+)$/, 'Open $1: $2').replace(/^(?!Open)./, (c) => c.toUpperCase()) }))))
</script>

<template>
  <div class="step-card">
    <p class="step-kind"><KindIcon :kind="step.kind" /><span><strong>{{ step.kind }}</strong> {{ step.hours }} {{ step.hours === 1 ? 'hour' : 'hours' }}</span></p>
    <h3 v-html="step.html" />
    <dl>
      <div><dt>How</dt><dd v-html="step.how" /></div>
      <div><dt>Done when</dt><dd v-html="step.done" /></div>
    </dl>
    <div class="step-actions">
      <a v-for="b in buttons" :key="b.href" class="solid" :href="withBase(b.href)">{{ b.text }}</a>
      <button v-if="!first" type="button" :class="done || buttons.length ? 'quiet' : 'solid'" @click="$emit('tick')">{{ done ? 'Not done after all' : 'I’ve done this' }}</button>
    </div>
  </div>
</template>
