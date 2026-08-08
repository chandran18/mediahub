<script setup>
const props = defineProps({
  t: { type: Object, required: true },
  lang: { type: String, required: true },
  ai: { type: Object, required: true }, // return of useAi()
  subscription: { type: Object, required: true }, // state of useSubscription()
})
const { state, pickTool, generate, regenerate } = props.ai

function copyOutput() {
  navigator.clipboard?.writeText(state.text)
}

function creditsLine(lang) {
  const left = Math.max(0, (props.subscription.ai_credits_total || 0) - (props.subscription.ai_credits_used || 0))
  const total = props.subscription.ai_credits_total || 0
  return lang === 'fr' ? `${left} crédits IA sur ${total} restants ce mois-ci` : `${left} of ${total} free AI credits left this month`
}
</script>

<template>
  <section
    class="rise"
    style="
      border: 1px solid var(--color-divider);
      border-radius: 14px;
      padding: 22.4px;
      background: var(--color-surface);
      display: flex;
      flex-wrap: wrap;
      gap: 22.4px;
      margin-top: 22.4px;
    "
  >
    <div style="flex: 1 1 320px">
      <div style="display: flex; align-items: center; gap: 6px; font-size: 11px; text-transform: uppercase; letter-spacing: 0.1em; color: var(--color-accent); margin-bottom: 8px">
        <svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2l1.8 5.4L19 9l-5.2 1.6L12 16l-1.8-5.4L5 9l5.2-1.6z" /></svg>
        {{ t.aiKicker }}
      </div>
      <h3>{{ t.aiTitle }}</h3>
      <p style="font-size: 13.5px; color: color-mix(in srgb, var(--color-text) 65%, transparent); max-width: 52ch">{{ t.aiSub }}</p>
    </div>

    <div style="flex: 1 1 300px; display: flex; flex-direction: column; gap: 11.2px">
      <div style="display: flex; flex-wrap: wrap; gap: 8.4px">
        <button
          v-for="tool in t.tools"
          :key="tool.id"
          type="button"
          style="padding: 6px 11px; border-radius: 8px; font-size: 12.5px; border: 1px solid; background: transparent; cursor: pointer; font-family: inherit"
          :style="
            state.tool === tool.id
              ? { borderColor: 'var(--color-accent)', color: 'var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 12%, transparent)' }
              : { borderColor: 'var(--color-divider)', color: 'color-mix(in srgb, var(--color-text) 72%, transparent)' }
          "
          @click="pickTool(tool.id)"
        >
          {{ tool.label }}
        </button>
      </div>

      <div
        style="
          border-radius: 8px;
          border: 1px solid var(--color-divider);
          padding: 16.8px;
          background: var(--color-bg);
          min-height: 118px;
          display: flex;
          align-items: center;
          justify-content: center;
          text-align: center;
        "
      >
        <div v-if="state.busy" style="display: flex; flex-direction: column; align-items: center; gap: 8px">
          <span class="spinner"></span>
          <span style="font-size: 13px; color: color-mix(in srgb, var(--color-text) 65%, transparent)">{{ t.generating }}</span>
        </div>
        <div v-else-if="state.outTool" class="rise" style="text-align: left; width: 100%">
          <p style="font-size: 14px; white-space: pre-wrap; margin: 0 0 11.2px">{{ state.text }}</p>
          <div style="display: flex; gap: 8.4px">
            <button class="btn btn-secondary" @click="regenerate">{{ t.regenerate }}</button>
            <button class="btn btn-ghost" @click="copyOutput">{{ t.copy }}</button>
          </div>
        </div>
        <div v-else style="display: flex; flex-direction: column; align-items: center; gap: 8px">
          <button class="btn btn-primary" @click="generate">{{ t.generate }}</button>
          <span v-if="subscription.plan === 'Free'" style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 45%, transparent)">
            {{ creditsLine(lang) }}
          </span>
        </div>
        <div v-if="state.error" style="font-size: 12px; color: var(--color-accent-300); margin-top: 8px">{{ state.error }}</div>
      </div>
    </div>
  </section>
</template>
