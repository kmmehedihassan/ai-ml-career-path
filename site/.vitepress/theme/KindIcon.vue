<script setup>
// The five kinds of step, always with their name beside them.
defineProps({ kind: String, size: { type: Number, default: 40 } })
const PATHS = {
  Learn: 'M12 7C10 5.500 7 5 4 5.500V18c3-.500 6 0 8 1.500 2-1.500 5-2 8-1.500V5.500C17 5 14 5.500 12 7zm0 0v12',
  Practise: 'M12 4a8 8 0 1 0 8 8M12 8a4 4 0 1 0 4 4M12 12l7-7M19 5V2.500M19 5h2.500',
  Build: 'M4 14h7v6H4zM13 14h7v6h-7zM8.500 6h7v6h-7z',
  Explain: 'M4 5h16v11h-8l-4 4v-4H4zM8 9h8M8 12h5',
  Apply: 'M3 11l18-7-7 17-3-7zM11 14l10-10',
}
</script>

<template>
  <svg class="kind-icon" :class="`kind-${kind}`" viewBox="-6 -6 36 36" :width="size" :height="size" aria-hidden="true">
    <rect x="-6" y="-6" width="36" height="36" rx="9" />
    <path :d="PATHS[kind]" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
  </svg>
</template>
