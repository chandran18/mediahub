import { call } from 'frappe-ui'

// Fetch does a real metadata-only lookup (yt-dlp, no download) for reel/video
// URLs so the preview card shows the real creator/caption/thumbnail before
// the user commits — falling back to a demo persona for story/carousel URLs
// or whenever the real lookup fails (private/deleted post, rate limit, or a
// fake "Try:" sample link). See mediahub_ai/api/preview.py.
export const previewUrl = (url) => call('mediahub_ai.api.preview.preview', { url })

export const createDownload = (url, format) =>
  call('mediahub_ai.api.download.create_download', { url, format })

export const generateAi = (download, tool, lang) =>
  call('mediahub_ai.api.ai.generate', { download, tool, lang })

export const signUp = (email, full_name, password) =>
  call('mediahub_ai.api.auth.sign_up', { email, full_name, password })

// Returns { configured: false } if no Social Login Key is set up for this
// provider yet, or { configured: true, auth_url } to redirect to.
export const getOauthLoginUrl = (provider, redirect_to) =>
  call('mediahub_ai.api.auth.oauth_login_url', { provider, redirect_to })

export const changePlan = (plan) => call('mediahub_ai.api.billing.change_plan', { plan })

export const getSubscription = () => call('mediahub_ai.api.billing.get_subscription')

export const getDashboardStats = () => call('mediahub_ai.api.dashboard.get_stats')

export const getCollections = () => call('mediahub_ai.api.dashboard.get_collections')

export const createCollection = (title) => call('mediahub_ai.api.dashboard.create_collection', { title })
