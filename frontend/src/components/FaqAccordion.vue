<script setup>
import { ref } from 'vue'

const props = defineProps({
  items: { type: Array, required: true }, // [{ q, a }]
  openHeight: { type: Number, default: 260 },
  maxWidth: { type: [String, Number], default: '820px' },
})

const openIndex = ref(0)
function toggle(i) {
  openIndex.value = openIndex.value === i ? -1 : i
}
</script>

<template>
  <div :style="{ maxWidth: typeof maxWidth === 'number' ? maxWidth + 'px' : maxWidth }">
    <div v-for="(item, i) in items" :key="i" style="border-bottom: 1px solid var(--color-divider)">
      <div
        style="display: flex; justify-content: space-between; align-items: center; padding: 14px 0; cursor: pointer; font-family: var(--font-heading); font-weight: var(--font-heading-weight); font-size: 16px"
        @click="toggle(i)"
      >
        <span>{{ item.q }}</span>
        <span style="color: var(--color-accent); font-size: 18px; flex: none">{{ openIndex === i ? '−' : '+' }}</span>
      </div>
      <div
        style="overflow: hidden; transition: max-height 0.22s ease, padding-bottom 0.22s ease"
        :style="{ maxHeight: openIndex === i ? openHeight + 'px' : '0px', paddingBottom: openIndex === i ? '14px' : '0px' }"
      >
        <p style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 68%, transparent); margin: 0">{{ item.a }}</p>
      </div>
    </div>
  </div>
</template>
