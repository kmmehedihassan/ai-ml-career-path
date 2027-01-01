<script setup>
// Phone keyboards hide the symbols that code needs, so offer them in one tap.
defineProps({ sql: Boolean })
defineEmits(['type'])
const PYTHON = [':', '=', '(', ')', '[', ']', '"', '_', '#', '{', '}', '+', '-', '*', '/', '<', '>', '.', ',']
const SQL = ['*', ',', '(', ')', "'", '=', '<', '>', '.', ';', '_', '-']
</script>

<template>
  <div class="keys" role="group" aria-label="Symbols">
    <button v-if="!sql" type="button" @mousedown.prevent @click="$emit('type', '    ')">Tab</button>
    <button v-for="k in sql ? SQL : PYTHON" :key="k" type="button" @mousedown.prevent @click="$emit('type', k)">{{ k }}</button>
  </div>
</template>
