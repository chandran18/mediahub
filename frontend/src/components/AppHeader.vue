<script setup>
import { ref } from 'vue'
import { useI18n } from '@/i18n'
import { session } from '@/data/session'

defineProps({ active: { type: String, default: '' } })
const { lang, setLang, t } = useI18n()

const menuOpen = ref(false)

function navColor(key, active) {
  return active === key ? 'var(--color-accent)' : 'color-mix(in srgb, var(--color-text) 78%, transparent)'
}
</script>

<template>
  <header
    style="
      position: sticky;
      top: 0;
      z-index: 40;
      background: color-mix(in srgb, var(--color-bg) 90%, transparent);
      backdrop-filter: blur(12px);
      border-bottom: 1px solid var(--color-divider);
    "
  >
    <div class="container mh-header-row" style="display: flex; align-items: center; gap: 16.8px; padding: 11.2px 22.4px">
      <a href="/" style="display: flex; align-items: center; gap: 8px; margin-right: auto; text-decoration: none; color: var(--color-text)">
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="var(--color-accent)" stroke-width="1.6">
          <path d="M12 3v12m0 0l-4-4m4 4l4-4M4 17v2a2 2 0 002 2h12a2 2 0 002-2v-2" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
        <span style="font-family: var(--font-heading); font-weight: var(--font-heading-weight); font-size: 17px"
          >MediaHub<span style="color: var(--color-accent)"> AI</span></span
        >
      </a>

      <div class="mh-header-collapsible" style="display: flex; align-items: center; gap: 16.8px">
        <nav style="display: flex; gap: 16.8px">
          <a href="/" style="font-size: 14px; text-decoration: none" :style="{ color: navColor('home', active) }">{{ t.navHome }}</a>
          <a href="/dashboard" style="font-size: 14px; text-decoration: none" :style="{ color: navColor('dashboard', active) }">{{ t.navDash }}</a>
          <a href="/pricing" style="font-size: 14px; text-decoration: none" :style="{ color: navColor('pricing', active) }">{{ t.navPricing }}</a>
        </nav>

        <div class="seg" style="font-size: 12px">
          <span
            class="seg-opt"
            style="cursor: pointer"
            :style="lang === 'en' ? { color: 'var(--color-accent)', boxShadow: 'inset 0 0 0 1px var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 14%, transparent)' } : {}"
            @click="setLang('en')"
            >EN</span
          >
          <span
            class="seg-opt"
            style="cursor: pointer"
            :style="lang === 'fr' ? { color: 'var(--color-accent)', boxShadow: 'inset 0 0 0 1px var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 14%, transparent)' } : {}"
            @click="setLang('fr')"
            >FR</span
          >
        </div>

        <template v-if="session.isLoggedIn">
          <button class="btn btn-primary" style="min-height: 38px" @click="session.logout.submit()">
            {{ lang === 'fr' ? 'Se déconnecter' : 'Sign out' }}
          </button>
        </template>
        <template v-else>
          <a href="/signin" class="btn btn-secondary" style="min-height: 38px; text-decoration: none">{{ t.signIn }}</a>
          <a href="/signup" class="btn btn-primary" style="min-height: 38px; text-decoration: none">{{ t.getStarted }}</a>
        </template>
      </div>

      <button
        type="button"
        class="btn btn-secondary btn-icon mh-menu-toggle"
        :aria-expanded="menuOpen"
        :aria-label="lang === 'fr' ? 'Ouvrir le menu' : 'Open menu'"
        @click="menuOpen = !menuOpen"
      >
        <svg v-if="!menuOpen" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M4 7h16M4 12h16M4 17h16" stroke-linecap="round" />
        </svg>
        <svg v-else width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M6 6l12 12M18 6L6 18" stroke-linecap="round" />
        </svg>
      </button>
    </div>

    <div v-if="menuOpen" class="mh-mobile-panel rise">
      <nav style="display: flex; flex-direction: column; gap: 2px">
        <a href="/" style="font-size: 15px; padding: 10px 4px; text-decoration: none" :style="{ color: navColor('home', active) }">{{ t.navHome }}</a>
        <a href="/dashboard" style="font-size: 15px; padding: 10px 4px; text-decoration: none" :style="{ color: navColor('dashboard', active) }">{{ t.navDash }}</a>
        <a href="/pricing" style="font-size: 15px; padding: 10px 4px; text-decoration: none" :style="{ color: navColor('pricing', active) }">{{ t.navPricing }}</a>
      </nav>

      <div class="seg" style="font-size: 12px; margin-top: 11.2px">
        <span
          class="seg-opt"
          style="cursor: pointer; flex: 1; justify-content: center"
          :style="lang === 'en' ? { color: 'var(--color-accent)', boxShadow: 'inset 0 0 0 1px var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 14%, transparent)' } : {}"
          @click="setLang('en')"
          >EN</span
        >
        <span
          class="seg-opt"
          style="cursor: pointer; flex: 1; justify-content: center"
          :style="lang === 'fr' ? { color: 'var(--color-accent)', boxShadow: 'inset 0 0 0 1px var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 14%, transparent)' } : {}"
          @click="setLang('fr')"
          >FR</span
        >
      </div>

      <div style="display: flex; flex-direction: column; gap: 8.4px; margin-top: 11.2px">
        <template v-if="session.isLoggedIn">
          <button class="btn btn-primary btn-block" style="min-height: 42px; margin-top: 0" @click="session.logout.submit()">
            {{ lang === 'fr' ? 'Se déconnecter' : 'Sign out' }}
          </button>
        </template>
        <template v-else>
          <a href="/signin" class="btn btn-secondary btn-block" style="min-height: 42px; text-decoration: none; margin-top: 0">{{ t.signIn }}</a>
          <a href="/signup" class="btn btn-primary btn-block" style="min-height: 42px; text-decoration: none; margin-top: 0">{{ t.getStarted }}</a>
        </template>
      </div>
    </div>
  </header>
</template>

<style scoped>
.mh-menu-toggle {
  display: none;
}
.mh-mobile-panel {
  display: none;
}
@media (max-width: 720px) {
  .mh-header-collapsible {
    display: none !important;
  }
  .mh-menu-toggle {
    display: inline-flex;
  }
  .mh-mobile-panel {
    display: block;
    padding: 8.4px 22.4px 16.8px;
    border-top: 1px solid var(--color-divider);
  }
}
</style>
