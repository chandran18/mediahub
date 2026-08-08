<script setup>
import { useI18n } from '@/i18n'

const { t } = useI18n()
</script>

<template>
  <footer style="border-top: 1px solid var(--color-divider); padding: 22.4px">
    <div class="container" style="display: flex; flex-wrap: wrap; gap: 33.6px; justify-content: space-between">
      <div style="max-width: 38ch">
        <div style="font-size: 15px; font-family: var(--font-heading); font-weight: var(--font-heading-weight)">
          MediaHub<span style="color: var(--color-accent)"> AI</span>
        </div>
        <p style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 50%, transparent); margin-top: 5.6px">
          {{ t.legalNote }}
        </p>
      </div>
      <div style="display: flex; gap: 44.8px; flex-wrap: wrap">
        <div v-for="col in t.footerCols" :key="col.title">
          <div style="font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: color-mix(in srgb, var(--color-text) 45%, transparent); margin-bottom: 8.4px">
            {{ col.title }}
          </div>
          <div style="display: flex; flex-direction: column; gap: 5.6px">
            <a
              v-for="link in col.links"
              :key="link.label"
              :href="link.href"
              style="font-size: 12.5px; color: var(--color-accent); text-decoration: none"
              >{{ link.label }}</a
            >
          </div>
        </div>
      </div>
    </div>
  </footer>
</template>
