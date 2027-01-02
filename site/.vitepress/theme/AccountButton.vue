<script setup>
// The small button at the top of every page.
import { computed } from 'vue'
import { withBase } from 'vitepress'
import { account, configured } from './account.js'

const inside = computed(() => account.ready && account.user && account.state !== 'signin')
const trouble = computed(() => inside.value && ['full', 'busy', 'problem', 'offline'].includes(account.state))
</script>

<template>
  <a v-if="configured" :href="withBase('/account')" :class="['account-button', { inside }]" :aria-label="inside ? `Your account: ${account.user.email}${trouble ? '. Not saved yet' : ''}` : undefined">
    <template v-if="inside">{{ (account.user.name || account.user.email)[0].toUpperCase() }}<i v-if="trouble" /></template>
    <template v-else>Sign in<span v-if="account.ready && account.user">&nbsp;again</span></template>
  </a>
</template>
