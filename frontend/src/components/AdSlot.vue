<script setup>
import { useI18n } from '@/i18n'

const props = defineProps({
  width: { type: Number, required: true },
  height: { type: Number, required: true },
  minHeight: { type: Number, required: true },
  adFree: { type: Boolean, default: false },
})
const { lang, t } = useI18n()
</script>

<template>
  <div v-if="!adFree" class="ad-slot" :style="{ minHeight: minHeight + 'px' }">
    <div class="ad-label">{{ t.adLabel }} · {{ width }} × {{ height }}</div>
    <div class="ad-desc">{{ width }}×{{ height }} {{ lang === 'fr' ? 'emplacement publicitaire' : 'ad placement' }}</div>
    <a href="/pricing" class="ad-note">{{ t.adNote }}</a>
  </div>
</template>
