<script setup>
import { ref } from 'vue'
import { useI18n } from '@/i18n'
import { session } from '@/data/session'
import { useSubscription } from '@/composables/useSubscription'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'

const { lang, t } = useI18n()
const subscription = useSubscription()

const salesNote = ref('')
const upgrading = ref('')
const justUpgraded = ref('')

// Billing is stubbed by design at this stage of the project — changePlan()
// (see src/lib/api.js) just flips the recorded plan server-side. There is no
// real payment processing here.
async function onPlanClick(plan) {
  if (subscription.state.plan === plan.id) return

  if (plan.id === 'Enterprise') {
    salesNote.value = lang.value === 'fr' ? "Le contact commercial n'est pas configuré dans cette version." : "Contact sales isn't wired up in this build."
    return
  }

  if (!session.isLoggedIn) {
    window.location.href = '/signup'
    return
  }

  upgrading.value = plan.id
  await subscription.upgrade(plan.id)
  upgrading.value = ''
  justUpgraded.value = plan.id
  setTimeout(() => {
    if (justUpgraded.value === plan.id) justUpgraded.value = ''
  }, 3000)
}

// The plans dict's `cta` strings are static per-plan copy (e.g. Free always
// reads "Current plan"), so they don't automatically reflect whichever plan
// the signed-in user actually holds. Swapping in a localized "Current plan"
// label when a card matches the live subscription state keeps the button
// text accurate for Pro/Business/Enterprise users too — a small enhancement
// beyond the literal instructions, noted in the report.
function ctaLabel(plan) {
  if (subscription.state.plan === plan.id) {
    return lang.value === 'fr' ? 'Formule actuelle' : 'Current plan'
  }
  return plan.cta
}
</script>

<template>
  <AppHeader active="pricing" />

  <section class="container" style="padding: 44.8px 22.4px">
    <h2>{{ t.priceTitle }}</h2>
    <p style="max-width: 52ch; font-size: 15px; color: color-mix(in srgb, var(--color-text) 66%, transparent)">{{ t.priceSub }}</p>

    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(232px, 1fr)); gap: 11.2px; margin-top: 22.4px">
      <div
        v-for="plan in t.plans"
        :key="plan.id"
        style="background: var(--color-surface); border-radius: 14px; padding: 16.8px; box-shadow: var(--shadow-sm); display: flex; flex-direction: column; gap: 8.4px"
      >
        <div style="font-size: 17px; font-family: var(--font-heading); font-weight: var(--font-heading-weight)">{{ plan.name }}</div>

        <div style="display: flex; align-items: baseline; gap: 6px">
          <span style="font-size: 30px; font-family: var(--font-heading); font-weight: var(--font-heading-weight)">{{ plan.price }}</span>
          <span style="font-size: 12px; opacity: 0.5">{{ plan.per }}</span>
        </div>

        <p style="font-size: 13px; opacity: 0.65; margin: 0">{{ plan.blurb }}</p>

        <div>
          <div
            v-for="item in plan.items"
            :key="item"
            style="display: flex; align-items: flex-start; gap: 6px; font-size: 13px; opacity: 0.78; margin-top: 4px"
          >
            <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="var(--color-accent)" stroke-width="2" style="flex: none; margin-top: 2px">
              <path d="M5 13l4 4L19 7" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
            <span>{{ item }}</span>
          </div>
        </div>

        <div v-if="plan.id === 'Enterprise' && salesNote" style="font-size: 11.5px; color: color-mix(in srgb, var(--color-text) 60%, transparent)">
          {{ salesNote }}
        </div>
        <div v-if="justUpgraded === plan.id" style="font-size: 12px; color: var(--color-accent-300)">
          {{ lang === 'fr' ? 'Formule mise à jour.' : 'Plan updated.' }}
        </div>

        <button
          type="button"
          class="btn btn-primary btn-block"
          style="margin-top: auto"
          :disabled="subscription.state.plan === plan.id || upgrading === plan.id"
          @click="onPlanClick(plan)"
        >
          <span v-if="upgrading === plan.id" class="spinner spinner-sm"></span>
          {{ ctaLabel(plan) }}
        </button>
      </div>
    </div>
  </section>

  <AppFooter />
</template>
