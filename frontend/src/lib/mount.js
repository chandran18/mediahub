import { createApp } from 'vue'
import { frappeRequest, resourcesPlugin, setConfig } from 'frappe-ui'

import '../index.css'
import '../nocturne.css'

// Every page is styled with plain HTML + the Nocturne CSS classes (.btn,
// .input, .card, ...) rather than frappe-ui's Vue component library, so
// nothing here registers frappe-ui components globally — that pulled in the
// component library's full dependency tree (tiptap, echarts, floating-ui...)
// on every single page for zero use. Only the resource/data-fetching layer
// (createResource & co., used by session.js/user.js/api.js) is needed.

/** Mount a Vue island into #app, wired with frappe-ui's resource layer. */
export function mountIsland(Component) {
  setConfig('resourceFetcher', frappeRequest)

  const app = createApp(Component)
  app.use(resourcesPlugin)
  app.mount('#app')
  return app
}
