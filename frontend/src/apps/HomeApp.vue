<script setup>
import { useI18n } from '@/i18n'
import { useDownloader } from '@/composables/useDownloader'
import { useAi } from '@/composables/useAi'
import { useSubscription } from '@/composables/useSubscription'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'
import DownloaderPanel from '@/components/DownloaderPanel.vue'
import AiPanel from '@/components/AiPanel.vue'
import AdSlot from '@/components/AdSlot.vue'
import FaqAccordion from '@/components/FaqAccordion.vue'
import HowItWorks from '@/components/home/HowItWorks.vue'
import Features from '@/components/home/Features.vue'
import Trending from '@/components/home/Trending.vue'
import Platforms from '@/components/home/Platforms.vue'
import Testimonials from '@/components/home/Testimonials.vue'
import SeoHub from '@/components/home/SeoHub.vue'
import LongCopy from '@/components/home/LongCopy.vue'

const { lang, t } = useI18n()
const downloader = useDownloader()
const ai = useAi(downloader.state, lang)
const subscription = useSubscription()
</script>

<template>
  <AppHeader active="home" />

  <section class="container" style="padding: 44.8px 22.4px 22.4px; display: flex; flex-wrap: wrap; gap: 33.6px; align-items: stretch">
    <div style="flex: 1 1 100%">
      <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 11.2px">
        <span style="width: 18px; height: 1px; background: var(--color-accent)"></span>
        <span style="font-size: 11px; text-transform: uppercase; letter-spacing: 0.1em; color: var(--color-accent)">{{ t.heroKicker }}</span>
      </div>
      <h1 style="font-size: clamp(30px, 4.4vw, 46px); letter-spacing: -0.02em; text-wrap: pretty">{{ t.heroTitle }}</h1>
      <p style="font-size: 16px; color: color-mix(in srgb, var(--color-text) 68%, transparent); max-width: 46ch">{{ t.heroSub }}</p>
      <div style="display: flex; gap: 16.8px; flex-wrap: wrap; margin-top: 11.2px">
        <span
          v-for="fact in t.heroFacts"
          :key="fact"
          style="font-size: 12px; color: color-mix(in srgb, var(--color-text) 55%, transparent); display: flex; align-items: center; gap: 6px"
        >
          <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="var(--color-accent)" stroke-width="2">
            <path d="M5 13l4 4L19 7" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          {{ fact }}
        </span>
      </div>
    </div>
    <div style="flex: 1 1 100%">
      <DownloaderPanel :t="t" :downloader="downloader" />
    </div>
  </section>

  <div class="container">
    <AiPanel v-if="downloader.state.status === 'done'" :t="t" :lang="lang" :ai="ai" :subscription="subscription.state" />
  </div>

  <div class="container" style="margin-top: 44.8px">
    <AdSlot :width="728" :height="90" :min-height="104" :ad-free="subscription.state.is_ad_free" />
  </div>

  <HowItWorks :t="t" />
  <Features :t="t" />
  <Trending :t="t" />

  <div class="container" style="margin-top: 44.8px">
    <AdSlot :width="970" :height="250" :min-height="250" :ad-free="subscription.state.is_ad_free" />
  </div>

  <Platforms :t="t" />
  <Testimonials :t="t" />

  <section class="container" style="margin-top: 44.8px">
    <h2>{{ t.faqTitle }}</h2>
    <FaqAccordion :items="t.faqs" :open-height="260" max-width="820px" />
  </section>

  <SeoHub :t="t" />
  <LongCopy :t="t" />

  <AppFooter />
</template>
