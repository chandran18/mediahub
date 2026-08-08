<script setup>
defineProps({
  t: { type: Object, required: true },
})
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <h2>{{ t.featTitle }}</h2>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 11.2px; margin-top: 16.8px">
      <div class="card elev-sm" v-for="f in t.features" :key="f.k">
        <div class="card-kicker">{{ f.k }}</div>
        <div class="card-title">{{ f.t }}</div>
        <p class="card-body">{{ f.b }}</p>
      </div>
    </div>
  </section>
</template>
