<script setup>
defineProps({
  t: { type: Object, required: true },
})

// Real, separate page routes in this app (not client-side router paths) —
// mapped locally since the i18n dict only carries the page `slug`.
const hrefBySlug = {
  reel: '/instagram-reel-downloader',
  story: '/instagram-story-downloader',
  photo: '/instagram-photo-downloader',
  audio: '/instagram-audio-extractor',
  profile: '/instagram-profile-picture-downloader',
  website: '/website-downloader',
}
</script>

<template>
  <section class="container" style="margin-top: 44.8px">
    <h2>{{ t.seoHubTitle }}</h2>
    <p style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 60%, transparent); max-width: 56ch">{{ t.seoHubSub }}</p>
    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(258px, 1fr)); gap: 11.2px; margin-top: 16.8px">
      <a
        v-for="page in t.seoPages"
        :key="page.slug"
        :href="hrefBySlug[page.slug]"
        style="border: 1px solid var(--color-divider); border-radius: 8px; padding: 16.8px; min-height: 104px; display: flex; flex-direction: column; text-decoration: none; color: inherit"
      >
        <div style="font-size: 10px; text-transform: uppercase; letter-spacing: 0.08em; color: var(--color-accent)">{{ page.kicker }}</div>
        <div style="font-size: 16.5px; margin-top: 6px">{{ page.h1 }}</div>
        <div style="font-size: 12px; opacity: 0.5; margin-top: auto">{{ page.schema }}</div>
      </a>
    </div>
  </section>
</template>
