<script setup>
defineProps({
  t: { type: Object, required: true },
})
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <h2>{{ t.stepsTitle }}</h2>
    <p style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 60%, transparent); max-width: 52ch">{{ t.stepsSub }}</p>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 11.2px; margin-top: 16.8px">
      <div
        v-for="step in t.steps"
        :key="step.n"
        style="padding: 16.8px; border: 1px solid var(--color-divider); border-radius: 8px"
      >
        <div style="font-size: 12px; color: var(--color-accent)">{{ step.n }}</div>
        <div style="font-size: 17px; margin-top: 6px">{{ step.t }}</div>
        <p style="font-size: 13px; opacity: 0.65; margin: 6px 0 0">{{ step.b }}</p>
      </div>
    </div>
  </section>
</template>
