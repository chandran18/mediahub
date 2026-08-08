import { computed, ref } from 'vue'
import en from './en'
import fr from './fr'

const dict = { en, fr }

function initialLang() {
  const fromDom = document.getElementById('app')?.dataset?.lang
  if (fromDom === 'en' || fromDom === 'fr') return fromDom
  const stored = window.localStorage.getItem('mh-lang')
  if (stored === 'en' || stored === 'fr') return stored
  return 'en'
}

const lang = ref(initialLang())

function setLang(value) {
  if (value !== 'en' && value !== 'fr') return
  lang.value = value
  window.localStorage.setItem('mh-lang', value)
  document.documentElement.setAttribute('lang', value)
}

export function useI18n() {
  const t = computed(() => dict[lang.value])
  return { lang, setLang, t }
}
