<script setup>
// Shows its text only when accounts are switched on.
import { configured } from './account.js'
</script>

<template><slot v-if="configured" /></template>
