<script setup>
defineProps({
  t: { type: Object, required: true },
})
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <h2>{{ t.testTitle }}</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 11.2px; margin-top: 16.8px">
      <div
        v-for="test in t.testimonials"
        :key="test.who"
        style="background: var(--color-surface); border-radius: 8px; padding: 16.8px; display: flex; flex-direction: column; gap: 11.2px"
      >
        <p style="font-size: 14.5px; line-height: 1.5; margin: 0">{{ test.quote }}</p>
        <div style="display: flex; align-items: center; gap: 8.4px; margin-top: auto">
          <div style="width: 28px; height: 28px; flex: none; border-radius: 50%; background: var(--color-accent-800); color: var(--color-accent-100); display: flex; align-items: center; justify-content: center; font-size: 12px">{{ test.initials }}</div>
          <span style="font-size: 12px; opacity: 0.6">{{ test.who }}</span>
        </div>
      </div>
    </div>
  </section>
</template>
