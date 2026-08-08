import { reactive } from 'vue'
import { createDownload, previewUrl } from '@/lib/api'

/** The downloader state machine. Fetch does a real metadata-only lookup for
 * reel/video URLs (see api/preview.py) so the preview card shows the real
 * creator/caption/thumbnail before the user commits to a download; it falls
 * back to a demo persona for story/carousel URLs or whenever the real lookup
 * fails. Download always commits to the real backend. */
export function useDownloader() {
  const state = reactive({
    url: '',
    status: 'idle', // idle | invalid | fetching | ready | downloading | done
    media: null, // { media_kind, author_name, author_handle, caption, duration, thumbnail, is_real }
    fmt: 'MP4',
    agree: false,
    result: null,
    error: null,
  })

  // Mirrors the backend's GENERIC_URL_RE (mediahub_ai/api/download.py): any
  // real http(s) URL with a host is accepted, not just the named platforms —
  // the Website downloader tool leans on yt-dlp's generic extractor to pull
  // media out of arbitrary pages too.
  const VALID_URL_RE = /^https?:\/\/[^\s/]+\.[^\s/]+/i

  let fetchToken = 0
  async function fetchMedia() {
    const raw = (state.url || '').trim()
    if (!VALID_URL_RE.test(raw)) {
      state.status = 'invalid'
      state.media = null
      return
    }
    const token = ++fetchToken
    state.status = 'fetching'
    state.media = null
    state.agree = false
    state.result = null
    try {
      const media = await previewUrl(raw)
      if (token !== fetchToken) return // a newer fetch/clear superseded this one
      state.media = media
      state.fmt = 'MP4'
      state.status = 'ready'
    } catch (e) {
      if (token !== fetchToken) return
      state.status = 'invalid'
    }
  }

  function useSample(url) {
    state.url = url
    state.status = 'idle'
    state.media = null
  }

  async function startDownload() {
    if (!state.agree || state.status !== 'ready') return
    state.status = 'downloading'
    state.error = null
    try {
      const res = await createDownload(state.url, state.fmt)
      state.result = res
      state.status = 'done'
      const a = document.createElement('a')
      a.href = res.file_download_url
      a.click()
    } catch (e) {
      state.status = 'ready'
      state.error = e.messages?.[0] || e.message || String(e)
    }
  }

  function reset() {
    fetchToken++
    Object.assign(state, {
      url: '',
      status: 'idle',
      media: null,
      fmt: 'MP4',
      agree: false,
      result: null,
      error: null,
    })
  }

  return { state, fetchMedia, useSample, startDownload, reset }
}
