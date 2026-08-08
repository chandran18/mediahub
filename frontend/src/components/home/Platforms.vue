<script setup>
defineProps({
  t: { type: Object, required: true },
})
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <h2>{{ t.platTitle }}</h2>
    <p style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 60%, transparent)">{{ t.platSub }}</p>
    <div style="display: flex; flex-direction: column; gap: 8.4px; margin-top: 16.8px">
      <div
        v-for="p in t.platforms"
        :key="p.name"
        style="display: flex; justify-content: space-between; align-items: center; padding: 11.2px 14px; border-radius: 8px; border: 1px solid var(--color-divider)"
      >
        <span style="font-size: 13.5px">{{ p.name }}</span>
        <span class="tag tag-outline">{{ p.status }}</span>
      </div>
    </div>
  </section>
</template>
