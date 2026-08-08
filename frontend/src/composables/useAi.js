import { reactive, watch } from 'vue'
import { generateAi } from '@/lib/api'

/** The AI panel's state. Stores the resolved tool KEY (state.outTool), not
 * the resolved text, per the design's own critical note — so switching
 * language re-fetches the same tool's output in the new language rather
 * than going stale. */
export function useAi(downloaderState, lang) {
  const state = reactive({
    tool: 'caption',
    outTool: null,
    busy: false,
    text: '',
    error: null,
  })

  function pickTool(tool) {
    state.tool = tool
    state.outTool = null
    state.text = ''
    state.error = null
  }

  async function run(tool) {
    if (!downloaderState.result) return
    state.busy = true
    state.error = null
    try {
      const res = await generateAi(downloaderState.result.name, tool, lang.value)
      state.text = res.text
      state.outTool = tool
    } catch (e) {
      state.error = e.messages?.[0] || e.message || String(e)
    } finally {
      state.busy = false
    }
  }

  const generate = () => run(state.tool)
  const regenerate = () => run(state.outTool || state.tool)

  watch(lang, async (newLang) => {
    if (!state.outTool || !downloaderState.result) return
    state.busy = true
    try {
      const res = await generateAi(downloaderState.result.name, state.outTool, newLang)
      state.text = res.text
    } finally {
      state.busy = false
    }
  })

  return { state, pickTool, generate, regenerate }
}
