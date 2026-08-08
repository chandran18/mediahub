<script setup>
import { computed } from 'vue'

const props = defineProps({
  t: { type: Object, required: true },
})

// No real trending-media data source exists yet in this build, so we cycle
// through the three sample media entries already present in the i18n dict
// (t.media.reel / .carousel / .story) to fill 6 decorative placeholder cards.
const placeholders = computed(() => {
  const keys = ['reel', 'carousel', 'story']
  return Array.from({ length: 6 }, (_, i) => props.t.media[keys[i % keys.length]])
})
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <div style="display: flex; justify-content: space-between; align-items: flex-end; flex-wrap: wrap; gap: 11.2px">
      <div>
        <h2>{{ t.trendTitle }}</h2>
        <p style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 60%, transparent)">{{ t.trendSub }}</p>
      </div>
      <a href="#" class="btn btn-ghost">{{ t.viewAll }}</a>
    </div>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(168px, 1fr)); gap: 11.2px; margin-top: 16.8px">
      <div
        v-for="(m, i) in placeholders"
        :key="i"
        style="background: var(--color-surface); border-radius: 8px; box-shadow: var(--shadow-sm); overflow: hidden"
      >
        <div style="aspect-ratio: 9 / 14; background: var(--color-neutral-900)"></div>
        <div style="padding: 8.4px 11.2px 11.2px">
          <div style="font-size: 13px">{{ m.handle }}</div>
          <div style="font-size: 11px; display: flex; justify-content: space-between; margin-top: 4px; color: color-mix(in srgb, var(--color-text) 55%, transparent)">
            <span>{{ m.kind }}</span>
            <span>{{ m.meta }}</span>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>
