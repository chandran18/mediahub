import { reactive } from 'vue'
import { changePlan, getSubscription } from '@/lib/api'

export function useSubscription() {
  const state = reactive({
    plan: 'Guest',
    ai_credits_total: 0,
    ai_credits_used: 0,
    is_ad_free: false,
    loaded: false,
  })

  async function load() {
    const res = await getSubscription()
    Object.assign(state, res, { loaded: true })
  }

  async function upgrade(plan) {
    const res = await changePlan(plan)
    await load()
    return res
  }

  load()

  return { state, load, upgrade }
}
