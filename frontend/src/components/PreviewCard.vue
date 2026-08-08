<script setup>
import FormatChips from './FormatChips.vue'
import RightsGate from './RightsGate.vue'

const props = defineProps({ t: { type: Object, required: true }, state: { type: Object, required: true } })
const emit = defineEmits(['download', 'clear'])
</script>

<template>
  <div class="rise" style="display: flex; flex-wrap: wrap; gap: 16.8px">
    <div
      style="
        width: 120px;
        height: 160px;
        border-radius: 8px;
        background: var(--color-neutral-900);
        flex: none;
        overflow: hidden;
        display: flex;
        align-items: center;
        justify-content: center;
        text-align: center;
        font-size: 11px;
        color: color-mix(in srgb, var(--color-text) 45%, transparent);
      "
    >
      <img
        v-if="state.media.thumbnail"
        :src="state.media.thumbnail"
        alt=""
        style="width: 100%; height: 100%; object-fit: cover"
      />
      <span v-else>{{ t.dropThumb }}</span>
    </div>

    <div style="flex: 1 1 200px; display: flex; flex-direction: column; gap: 5.6px; min-width: 200px">
      <div style="display: flex; gap: 6px; flex-wrap: wrap">
        <span class="tag tag-accent">{{ state.media.media_kind }}</span>
        <span v-if="state.media.duration" class="tag tag-neutral">{{ state.media.duration }}</span>
      </div>
      <div style="font-size: 17px; font-family: var(--font-heading); font-weight: var(--font-heading-weight)">
        {{ state.media.author_name }}
      </div>
      <div style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 50%, transparent)">
        {{ state.media.author_handle }}
      </div>
      <p style="font-size: 13px; color: color-mix(in srgb, var(--color-text) 72%, transparent); margin: 0">
        {{ state.media.caption }}
      </p>

      <div style="margin-top: 8px">
        <div
          style="
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: color-mix(in srgb, var(--color-text) 55%, transparent);
            margin-bottom: 6px;
          "
        >
          {{ t.formatsLabel }}
        </div>
        <FormatChips :formats="t.formats" v-model="state.fmt" />
      </div>

      <div style="margin-top: 11.2px">
        <RightsGate v-model="state.agree" :label="t.rights" />
      </div>

      <div style="display: flex; gap: 8.4px; margin-top: 8.4px; flex-wrap: wrap">
        <button
          class="btn btn-primary"
          style="min-height: 40px"
          :disabled="!state.agree || state.status === 'downloading'"
          @click="emit('download')"
        >
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
            <path d="M12 3v12m0 0l-4-4m4 4l4-4M4 17v2a2 2 0 002 2h12a2 2 0 002-2v-2" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          {{ state.status === 'downloading' ? t.downloading : t.download }}
        </button>
        <button class="btn btn-secondary" style="min-height: 40px" @click="emit('clear')">{{ t.clear }}</button>
      </div>

      <div v-if="state.error" style="font-size: 12px; color: var(--color-accent-300); margin-top: 4px">{{ state.error }}</div>
    </div>
  </div>
</template>
