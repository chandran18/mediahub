<script setup>
defineProps({
  t: { type: Object, required: true },
})
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <h2 style="font-size: clamp(20px, 2.2vw, 25px)">{{ t.seoTitle }}</h2>
    <p
      v-for="(para, i) in t.seoBody"
      :key="i"
      style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 62%, transparent); max-width: 760px"
    >{{ para }}</p>
  </section>
</template>
