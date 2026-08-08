<script setup>
import { ref, computed } from 'vue'
import { useI18n } from '@/i18n'
import { session } from '@/data/session'
import { signUp, getOauthLoginUrl } from '@/lib/api'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'

const { lang, t } = useI18n()

function initialMode() {
  const domMode = document.getElementById('app')?.dataset?.mode
  return domMode === 'signup' ? 'signup' : 'signin'
}

const mode = ref(initialMode())

const name = ref('')
const email = ref('')
const password = ref('')
const remember = ref(false)
const formError = ref('')
const oauthNote = ref('')
const oauthLoading = ref('')
const submitting = ref(false)

// No dedicated short i18n keys exist for the mode-toggle segment labels
// (signInCta/signUpCta are full sentences meant for the submit button), so
// these four short literals are hardcoded per language rather than added to
// the shared dict — see report for this deviation.
const segLabels = computed(() =>
  lang.value === 'fr' ? { signin: 'Connexion', signup: 'Inscription' } : { signin: 'Sign in', signup: 'Sign up' }
)

const displayError = computed(
  () => formError.value || session.login.error?.messages?.[0] || session.login.error?.message || ''
)

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

function setMode(next) {
  mode.value = next
  formError.value = ''
}

async function onOauthClick(o) {
  oauthNote.value = ''
  oauthLoading.value = o.provider
  try {
    const res = await getOauthLoginUrl(o.provider, '/dashboard')
    if (res.configured) {
      window.location.href = res.auth_url
      return
    }
    oauthNote.value = `${o.label} ${t.value.oauthNotConfigured}`
  } catch (e) {
    oauthNote.value = e.messages?.[0] || e.message || String(e)
  } finally {
    oauthLoading.value = ''
  }
}

async function submit() {
  formError.value = ''

  if (mode.value === 'signin') {
    session.login.submit({ email: email.value, password: password.value })
    return
  }

  if (!name.value.trim()) {
    formError.value = lang.value === 'fr' ? 'Merci d’indiquer votre nom.' : 'Please enter your name.'
    return
  }
  if (!EMAIL_RE.test(email.value)) {
    formError.value = lang.value === 'fr' ? 'Cette adresse e-mail ne semble pas valide.' : 'That email address doesn’t look right.'
    return
  }
  if (password.value.length < 8) {
    formError.value = lang.value === 'fr' ? 'Le mot de passe doit contenir au moins 8 caractères.' : 'Password must be at least 8 characters.'
    return
  }

  submitting.value = true
  try {
    await signUp(email.value, name.value, password.value)
    session.login.submit({ email: email.value, password: password.value })
  } catch (e) {
    formError.value = e.messages?.[0] || e.message
    submitting.value = false
  }
}
</script>

<template>
  <AppHeader />

  <section class="container" style="display: flex; flex-wrap: wrap; gap: 44.8px; padding: 44.8px 22.4px; align-items: flex-start">
    <div style="flex: 1 1 340px">
      <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 11.2px">
        <span style="width: 18px; height: 1px; background: var(--color-accent)"></span>
        <span style="font-size: 11px; text-transform: uppercase; letter-spacing: 0.1em; color: var(--color-accent)">{{ t.authKicker }}</span>
      </div>
      <h1 style="font-size: clamp(28px, 3.6vw, 40px); letter-spacing: -0.02em">
        {{ mode === 'signin' ? t.signInTitle : t.signUpTitle }}
      </h1>
      <p style="font-size: 15.5px; color: color-mix(in srgb, var(--color-text) 66%, transparent); max-width: 44ch">
        {{ mode === 'signin' ? t.signInSub : t.signUpSub }}
      </p>
      <div style="display: flex; flex-direction: column; gap: 8.4px; margin-top: 22.4px">
        <span v-for="perk in t.authPerks" :key="perk" style="display: flex; align-items: center; gap: 8px; font-size: 14px">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="var(--color-accent)" stroke-width="2" style="flex: none">
            <path d="M5 13l4 4L19 7" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          {{ perk }}
        </span>
      </div>
    </div>

    <div style="flex: 1 1 400px; max-width: 440px">
      <div style="padding: 22.4px; border-radius: 14px; background: var(--color-surface); box-shadow: var(--shadow-md)">
        <div class="seg" style="font-size: 13px; margin-bottom: 16.8px; width: 100%">
          <button
            type="button"
            class="seg-opt"
            style="cursor: pointer; border: none; background: transparent; font-family: inherit; flex: 1; justify-content: center"
            :style="mode === 'signin' ? { color: 'var(--color-accent)', boxShadow: 'inset 0 0 0 1px var(--color-accent)' } : {}"
            @click="setMode('signin')"
          >
            {{ segLabels.signin }}
          </button>
          <button
            type="button"
            class="seg-opt"
            style="cursor: pointer; border: none; background: transparent; font-family: inherit; flex: 1; justify-content: center"
            :style="mode === 'signup' ? { color: 'var(--color-accent)', boxShadow: 'inset 0 0 0 1px var(--color-accent)' } : {}"
            @click="setMode('signup')"
          >
            {{ segLabels.signup }}
          </button>
        </div>

        <div style="display: flex; flex-direction: column; gap: 8.4px">
          <button
            v-for="o in t.oauth"
            :key="o.provider"
            type="button"
            class="btn btn-secondary"
            style="min-height: 46px; justify-content: flex-start; gap: 11.2px; padding-inline: 14px; width: 100%"
            :disabled="!!oauthLoading"
            @click="onOauthClick(o)"
          >
            <span
              style="
                width: 20px;
                height: 20px;
                background: var(--color-neutral-800);
                color: var(--color-neutral-100);
                border-radius: 5px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-size: 11px;
                flex: none;
              "
              >{{ o.mark }}</span
            >
            {{ o.label }}
            <span v-if="oauthLoading === o.provider" class="spinner spinner-sm" style="margin-left: auto"></span>
          </button>
        </div>

        <div v-if="oauthNote" class="rise" style="margin-top: 8.4px; font-size: 12px; color: color-mix(in srgb, var(--color-text) 60%, transparent)">
          {{ oauthNote }}
        </div>

        <div style="display: flex; align-items: center; gap: 11.2px; margin: 16.8px 0">
          <span style="flex: 1; height: 1px; background: var(--color-divider); opacity: 0.4"></span>
          <span style="font-size: 12px; opacity: 0.4; white-space: nowrap">{{ t.orEmail }}</span>
          <span style="flex: 1; height: 1px; background: var(--color-divider); opacity: 0.4"></span>
        </div>

        <form style="display: flex; flex-direction: column; gap: 11.2px" @submit.prevent="submit">
          <div v-if="mode === 'signup'" class="field">
            <label>{{ t.nameLabel }}</label>
            <input class="input" style="min-height: 44px" :placeholder="t.namePh" v-model="name" />
          </div>
          <div class="field">
            <label>{{ t.emailLabel }}</label>
            <input class="input" style="min-height: 44px" type="email" :placeholder="t.emailPh" v-model="email" />
          </div>
          <div class="field">
            <label>{{ t.passLabel }}</label>
            <input class="input" style="min-height: 44px" type="password" :placeholder="t.passPh" v-model="password" />
          </div>

          <div style="display: flex; align-items: center; justify-content: space-between; font-size: 12.5px">
            <label style="display: flex; align-items: center; gap: 6px; cursor: pointer">
              <input type="checkbox" v-model="remember" />
              {{ t.remember }}
            </label>
            <a href="#" style="color: var(--color-accent-300)">{{ t.forgot }}</a>
          </div>

          <div
            v-if="displayError"
            style="padding: 8.4px 11.2px; border-radius: 8px; background: var(--color-accent-900); color: var(--color-accent-200); font-size: 13px"
          >
            {{ displayError }}
          </div>

          <button
            type="submit"
            class="btn btn-primary btn-block"
            style="min-height: 46px; font-size: 14.5px"
            :disabled="submitting || session.login.loading"
          >
            <span v-if="submitting || session.login.loading" class="spinner spinner-sm"></span>
            {{ mode === 'signin' ? t.signInCta : t.signUpCta }}
          </button>
        </form>

        <p style="font-size: 11.5px; opacity: 0.45; margin-top: 16.8px">{{ t.authLegal }}</p>
      </div>
    </div>
  </section>

  <AppFooter />
</template>
