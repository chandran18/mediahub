<script setup>
import { computed } from 'vue'
import { useI18n } from '@/i18n'
import { useSubscription } from '@/composables/useSubscription'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'
import AdSlot from '@/components/AdSlot.vue'
import FaqAccordion from '@/components/FaqAccordion.vue'

const { lang, t } = useI18n()
const subscription = useSubscription()
const slug = document.getElementById('app')?.dataset?.seoSlug || 'reel'

// `t` is a computed ref keyed on `lang`, and seoPages content is localized,
// so `page` (and the related-pages list) must re-resolve whenever `t` changes —
// hence computed() rather than a plain const.
const page = computed(() => t.value.seoPages.find((p) => p.slug === slug) || t.value.seoPages[0])
const relatedPages = computed(() => t.value.seoPages.filter((p) => p.slug !== slug))

const routeBySlug = {
  reel: '/instagram-reel-downloader',
  story: '/instagram-story-downloader',
  photo: '/instagram-photo-downloader',
  audio: '/instagram-audio-extractor',
  profile: '/instagram-profile-picture-downloader',
  website: '/website-downloader',
}
</script>

<template>
  <AppHeader active="" />

  <div class="container" style="padding-top: 16.8px">
    <div style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 45%, transparent)">
      <a href="/" style="color: var(--color-accent-300); text-decoration: none">{{ t.seoBackHome }}</a>
      / {{ page.h1 }}
    </div>
  </div>

  <div class="container" style="display: flex; flex-wrap: wrap; gap: 44.8px; padding: 44.8px 22.4px">
    <div style="flex: 1 1 520px">
      <div style="font-size: 10px; text-transform: uppercase; letter-spacing: 0.1em; color: var(--color-accent)">{{ page.kicker }}</div>
      <h1 style="font-size: clamp(27px, 3.6vw, 40px); letter-spacing: -0.02em">{{ page.h1 }}</h1>
      <p
        v-for="(para, i) in page.intro"
        :key="i"
        style="font-size: 15px; color: color-mix(in srgb, var(--color-text) 70%, transparent); max-width: 66ch"
      >
        {{ para }}
      </p>
      <a href="/" class="btn btn-primary" style="min-height: 44px; text-decoration: none">{{ t.seoCta }}</a>

      <h3>{{ t.seoHowTitle }}</h3>
      <div
        v-for="(step, i) in page.how"
        :key="i"
        style="display: flex; gap: 11.2px; align-items: flex-start; margin-bottom: 11.2px"
      >
        <span
          style="
            width: 26px;
            height: 26px;
            border-radius: 50%;
            border: 1px solid var(--color-accent);
            color: var(--color-accent);
            font-size: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            flex: none;
          "
          >{{ i + 1 }}</span
        >
        <span style="font-size: 14.5px; color: color-mix(in srgb, var(--color-text) 82%, transparent)">{{ step }}</span>
      </div>

      <h3>{{ t.seoFaqTitle }}</h3>
      <FaqAccordion :items="page.faqs" :open-height="240" max-width="100%" />
    </div>

    <div style="flex: 1 1 300px">
      <div style="background: var(--color-surface); border-radius: 8px; padding: 16.8px">
        <h4>{{ t.seoSchemaTitle }}</h4>
        <div style="display: flex; flex-wrap: wrap; gap: 8.4px">
          <span v-for="type in page.schema.split(' · ')" :key="type" class="tag tag-outline">{{ type }}</span>
        </div>
        <p style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 55%, transparent); margin-top: 8.4px; margin-bottom: 0">
          {{ t.seoSchemaNote }}
        </p>
      </div>

      <div style="border: 1px solid var(--color-divider); border-radius: 8px; padding: 16.8px; margin-top: 16.8px">
        <h4>{{ t.seoRelated }}</h4>
        <div style="display: flex; flex-direction: column; gap: 8.4px">
          <a
            v-for="related in relatedPages"
            :key="related.slug"
            :href="routeBySlug[related.slug]"
            style="font-size: 13.5px; color: var(--color-accent-300); text-decoration: none"
            >{{ related.crumb }}</a
          >
        </div>
      </div>

      <div style="margin-top: 16.8px">
        <AdSlot :width="300" :height="250" :min-height="250" :ad-free="subscription.state.is_ad_free" />
      </div>
    </div>
  </div>

  <AppFooter />
</template>
