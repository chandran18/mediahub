<script setup>
defineProps({ formats: { type: Array, required: true }, modelValue: { type: String, default: '' } })
const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <div style="display: flex; flex-wrap: wrap; gap: 8.4px">
    <button
      v-for="f in formats"
      :key="f.id"
      type="button"
      style="padding: 6px 11px; border-radius: 8px; font-size: 12.5px; border: 1px solid; background: transparent; cursor: pointer; display: inline-flex; align-items: center; gap: 6px; font-family: inherit; color: inherit"
      :style="
        modelValue === f.id
          ? { borderColor: 'var(--color-accent)', color: 'var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 12%, transparent)' }
          : { borderColor: 'var(--color-divider)', color: 'color-mix(in srgb, var(--color-text) 72%, transparent)' }
      "
      @click="emit('update:modelValue', f.id)"
    >
      {{ f.label }}
      <span style="font-size: 11px; opacity: 0.55">{{ f.size }}</span>
    </button>
  </div>
</template>
