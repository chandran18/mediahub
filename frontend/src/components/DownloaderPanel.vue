<script setup>
import PreviewCard from './PreviewCard.vue'

const props = defineProps({ t: { type: Object, required: true }, downloader: { type: Object, required: true } })
const { state, fetchMedia, useSample, startDownload, reset } = props.downloader

const SAMPLE_URLS = {
  reel: 'https://www.instagram.com/reel/Cx4mP2So1Ab/',
  carousel: 'https://www.instagram.com/p/Cx4mP2So1Ab/',
  story: 'https://www.instagram.com/stories/mediahub.demo/123456789/',
  website: 'https://mediahub.demo/blog/behind-the-scenes',
}

function onKeydown(e) {
  if (e.key === 'Enter') fetchMedia()
}
</script>

<template>
  <div>
    <label style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 70%, transparent); display: block; margin-bottom: 5px">
      {{ t.urlLabel }}
    </label>
    <div style="display: flex; gap: 8.4px; flex-wrap: wrap">
      <div style="position: relative; flex: 1 1 240px; min-width: 240px">
        <svg
          width="16"
          height="16"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="1.8"
          style="position: absolute; left: 11px; top: 50%; transform: translateY(-50%); color: color-mix(in srgb, var(--color-text) 45%, transparent)"
        >
          <path d="M10 13a5 5 0 007.07 0l1.41-1.41a5 5 0 00-7.07-7.07L10 6" stroke-linecap="round" />
          <path d="M14 11a5 5 0 00-7.07 0L5.5 12.41a5 5 0 007.07 7.07L14 18" stroke-linecap="round" />
        </svg>
        <input
          class="input"
          style="padding-left: 34px; min-height: 42px; font-size: 14.5px"
          :placeholder="t.urlPlaceholder"
          v-model="state.url"
          @keydown="onKeydown"
        />
      </div>
      <button class="btn btn-primary" style="min-height: 42px; padding-inline: 18px" @click="fetchMedia">
        {{ t.fetchLabel }}
        <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M5 12h14m0 0l-6-6m6 6l-6 6" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
      </button>
    </div>

    <div style="display: flex; align-items: center; gap: 8px; margin-top: 8.4px; flex-wrap: wrap">
      <span style="font-size: 11px; color: color-mix(in srgb, var(--color-text) 45%, transparent)">{{ t.tryIt }}</span>
      <button
        v-for="s in t.samples"
        :key="s.k"
        type="button"
        style="
          font-size: 11px;
          padding: 3px 8px;
          border: 1px solid var(--color-divider);
          border-radius: 6px;
          background: transparent;
          color: inherit;
          cursor: pointer;
          font-family: inherit;
        "
        @click="useSample(SAMPLE_URLS[s.k])"
      >
        {{ s.label }}
      </button>
    </div>

    <div
      v-if="state.status === 'invalid'"
      class="rise"
      style="margin-top: 11.2px; padding: 8.4px 11.2px; border-radius: 8px; background: var(--color-accent-900); color: var(--color-accent-200); font-size: 13px"
    >
      {{ t.invalid }}
    </div>

    <div v-if="state.status === 'fetching'" style="margin-top: 16.8px; display: flex; gap: 16.8px; align-items: flex-start">
      <span class="spinner"></span>
      <div style="flex: 1">
        <div style="font-size: 13px; color: color-mix(in srgb, var(--color-text) 65%, transparent); margin-bottom: 8px">{{ t.fetching }}</div>
        <div style="display: flex; gap: 16.8px">
          <div class="pulse-line" style="width: 96px; height: 128px"></div>
          <div style="display: flex; flex-direction: column; gap: 8px; flex: 1; justify-content: center">
            <div class="pulse-line" style="height: 13px; width: 55%; opacity: 0.55"></div>
            <div class="pulse-line" style="height: 11px; width: 80%; opacity: 0.8; animation-delay: 0.1s"></div>
            <div class="pulse-line" style="height: 11px; width: 38%; opacity: 0.38; animation-delay: 0.2s"></div>
          </div>
        </div>
      </div>
    </div>

    <PreviewCard
      v-if="state.status === 'ready' || state.status === 'downloading' || state.status === 'done'"
      :t="t"
      :state="state"
      style="margin-top: 16.8px"
      @download="startDownload"
      @clear="reset"
    />

    <div
      v-if="state.status === 'done'"
      class="rise"
      style="margin-top: 11.2px; padding: 11.2px; border-radius: 8px; background: var(--color-accent-900); display: flex; align-items: center; gap: 8px"
    >
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="var(--color-accent-300)" stroke-width="1.8">
        <circle cx="12" cy="12" r="9" />
        <path d="M8 12l3 3 5-6" stroke-linecap="round" stroke-linejoin="round" />
      </svg>
      <span style="font-size: 13px; color: var(--color-accent-200)">{{ t.doneMsg }}</span>
    </div>
  </div>
</template>
