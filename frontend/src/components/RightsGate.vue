<script setup>
defineProps({ modelValue: { type: Boolean, default: false }, label: { type: String, required: true } })
const emit = defineEmits(['update:modelValue'])
</script>

<template>
  <label style="display: flex; align-items: flex-start; gap: 8px; cursor: pointer">
    <input
      type="checkbox"
      :checked="modelValue"
      style="width: 15px; height: 15px; accent-color: var(--color-accent); margin-top: 2px; flex: none"
      @change="emit('update:modelValue', $event.target.checked)"
    />
    <span style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 70%, transparent)">{{ label }}</span>
  </label>
</template>
