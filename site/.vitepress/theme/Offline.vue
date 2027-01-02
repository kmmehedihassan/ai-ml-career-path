<script setup>
import { computed } from 'vue'
import { offline, removeAll, saveAll } from './offline.js'
import Doel from './Doel.vue'

const size = computed(() => (offline.latest ? Math.round(offline.latest.bytes / 1e6) + 11 : 0))
const old = computed(() => offline.saved && offline.latest && offline.saved.build !== offline.latest.build)
const say = computed(() => {
  if (offline.busy) return offline.done < offline.total || !offline.total ? 'Packing my bag...' : 'Now Python. Almost there.'
  if (offline.saved) return old.value ? 'There is a newer version to pack.' : 'All packed. Turn off the internet and try me!'
  return 'Going somewhere without internet? Take me with you.'
})
async function install() {
  offline.install.prompt()
  await offline.install.userChoice
  offline.install = null
}
</script>

<template>
  <div class="offline">
    <div class="today-hello"><Doel quiet :mood="offline.saved && !old ? 'cheer' : 'happy'" :size="118" /><p class="bubble" aria-live="polite">{{ say }}</p></div>
    <div class="offline-box">
    <template v-if="offline.able">
      <div v-if="offline.busy" class="offline-bar">
        <progress :max="offline.total || 1" :value="offline.done" aria-label="Saving" />
        <span>{{ offline.done }} of {{ offline.total }} files</span>
      </div>
      <div v-else class="demo-buttons">
        <button v-if="!offline.saved || old" type="button" class="solid" @click="saveAll">{{ old ? 'Save the new version' : 'Save everything' }}</button>
        <button v-if="offline.saved" type="button" class="quiet" @click="removeAll">Remove the saved copy</button>
        <button v-if="offline.install" type="button" class="quiet" @click="install">Install as an app</button>
      </div>
      <p v-if="offline.problem" role="status"><strong>{{ offline.problem }}</strong></p>
      <p v-if="size && !offline.saved && !offline.busy">About {{ size }} MB. On mobile data, you may want to wait for Wi-Fi.</p>
    </template>
    <p v-else-if="offline.checked">This browser can’t save the site. Try a newer one, and not a private window.</p>
    </div>
  </div>
</template>
