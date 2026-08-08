<script setup>
import { ref, computed, onMounted } from 'vue'
import { createListResource, createDocumentResource } from 'frappe-ui'
import { useI18n } from '@/i18n'
import { useSubscription } from '@/composables/useSubscription'
import { session } from '@/data/session'
import { getDashboardStats, getCollections, createCollection } from '@/lib/api'
import AppHeader from '@/components/AppHeader.vue'
import AppFooter from '@/components/AppFooter.vue'
import AdSlot from '@/components/AdSlot.vue'

const { lang, t } = useI18n()
const subscription = useSubscription()

const activeTab = ref('history')
const tabs = computed(() => [
  { id: 'history', label: t.value.tabHistory },
  { id: 'favs', label: t.value.tabFavs },
  { id: 'coll', label: t.value.tabColl },
])

// — stats —
const stats = ref({ downloads: 0, favourites: 0, ai_generations: 0, storage_used: 0 })
const statTiles = computed(() => [
  { label: t.value.statDownloads, value: stats.value.downloads },
  { label: t.value.statFavs, value: stats.value.favourites },
  { label: t.value.statAi, value: stats.value.ai_generations },
  { label: t.value.statStorage, value: stats.value.storage_used },
])

// — history / favourites lists —
const listFields = ['name', 'author_name', 'author_handle', 'media_kind', 'format_label', 'favourite', 'creation']

const historyResource = createListResource({
  doctype: 'MediaHub Download',
  fields: listFields,
  filters: { user: session.user },
  orderBy: 'creation desc',
  pageLength: 50,
  auto: true,
})

const favsResource = createListResource({
  doctype: 'MediaHub Download',
  fields: listFields,
  filters: { user: session.user, favourite: 1 },
  orderBy: 'creation desc',
  pageLength: 50,
  auto: true,
})

const activeResource = computed(() => (activeTab.value === 'favs' ? favsResource : historyResource))
const rows = computed(() => activeResource.value.data || [])
const rowsLoading = computed(() => activeResource.value.list.loading && !activeResource.value.data)
const rowsEmpty = computed(() => !rowsLoading.value && rows.value.length === 0)

function formatDate(value) {
  if (!value) return ''
  return new Date(value).toLocaleDateString(lang.value === 'fr' ? 'fr-FR' : 'en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  })
}

// createDocumentResource's beforeSubmit hook does `Object.assign(out.doc, ...)`
// before the first GET ever resolves, which throws on a null doc — seed an
// empty doc synchronously (and skip the auto GET, since we only mutate here).
function docResource(name) {
  const doc = createDocumentResource({ doctype: 'MediaHub Download', name, auto: false })
  doc.setDoc({})
  return doc
}

function toggleFavourite(row) {
  docResource(row.name)
    .setValue.submit({ favourite: row.favourite ? 0 : 1 })
    .then(() => {
      historyResource.reload()
      favsResource.reload()
    })
}

function removeRow(row) {
  createDocumentResource({ doctype: 'MediaHub Download', name: row.name, auto: false })
    .delete.submit()
    .then(() => {
      historyResource.reload()
      favsResource.reload()
    })
}

// — collections —
const collections = ref([])
const newCollectionTitle = ref('')
const creatingCollection = ref(false)

async function addCollection() {
  const title = newCollectionTitle.value.trim()
  if (!title || creatingCollection.value) return
  creatingCollection.value = true
  try {
    const created = await createCollection(title)
    collections.value.push(created)
    newCollectionTitle.value = ''
  } finally {
    creatingCollection.value = false
  }
}

onMounted(async () => {
  stats.value = await getDashboardStats()
  collections.value = await getCollections()
})
</script>

<template>
  <AppHeader active="dashboard" />

  <section class="container" style="padding: 44.8px 22.4px">
    <h2>{{ t.dashTitle }}</h2>
    <p style="font-size: 14px; color: color-mix(in srgb, var(--color-text) 60%, transparent)">{{ t.dashSub }}</p>

    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 11.2px; margin-top: 16.8px">
      <div v-for="tile in statTiles" :key="tile.label" style="border: 1px solid var(--color-divider); border-radius: 8px; padding: 14px 16.8px">
        <div style="font-size: 11px; text-transform: uppercase; letter-spacing: 0.08em; color: color-mix(in srgb, var(--color-text) 52%, transparent)">
          {{ tile.label }}
        </div>
        <div style="font-size: 26px; font-family: var(--font-heading); font-weight: var(--font-heading-weight); margin-top: 2px">
          {{ tile.value }}
        </div>
      </div>
    </div>

    <div style="margin-top: 22.4px">
      <AdSlot :width="728" :height="90" :min-height="104" :ad-free="subscription.state.is_ad_free" />
    </div>

    <div style="display: flex; flex-wrap: wrap; gap: 8.4px; margin-top: 22.4px">
      <button
        v-for="tab in tabs"
        :key="tab.id"
        type="button"
        style="padding: 6px 11px; border-radius: 8px; font-size: 12.5px; border: 1px solid; background: transparent; cursor: pointer; font-family: inherit; color: inherit"
        :style="
          activeTab === tab.id
            ? { borderColor: 'var(--color-accent)', color: 'var(--color-accent)', background: 'color-mix(in srgb, var(--color-accent) 12%, transparent)' }
            : { borderColor: 'var(--color-divider)', color: 'color-mix(in srgb, var(--color-text) 72%, transparent)' }
        "
        @click="activeTab = tab.id"
      >
        {{ tab.label }}
      </button>
    </div>

    <!-- History / Favourites -->
    <template v-if="activeTab === 'history' || activeTab === 'favs'">
      <div v-if="!rowsEmpty" style="overflow-x: auto; margin-top: 16.8px">
        <table class="table">
          <thead>
            <tr>
              <th>{{ t.colTitle }}</th>
              <th>{{ t.colType }}</th>
              <th class="mh-col-optional">{{ t.colFormat }}</th>
              <th class="mh-col-optional">{{ t.colDate }}</th>
              <th></th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="row in rows" :key="row.name">
              <td>
                <div style="font-size: 14px">{{ row.author_name }}</div>
                <div style="font-size: 11px; color: color-mix(in srgb, var(--color-text) 45%, transparent)">{{ row.author_handle }}</div>
              </td>
              <td><span class="tag tag-neutral">{{ row.media_kind }}</span></td>
              <td class="mh-col-optional"><span style="font-size: 13px">{{ row.format_label }}</span></td>
              <td class="mh-col-optional"><span style="font-size: 13px; color: color-mix(in srgb, var(--color-text) 60%, transparent)">{{ formatDate(row.creation) }}</span></td>
              <td style="text-align: right">
                <div style="display: inline-flex; gap: 6px">
                  <button class="btn btn-icon btn-secondary" :title="t.fav" :aria-label="t.fav" @click="toggleFavourite(row)">
                    <svg
                      width="16"
                      height="16"
                      viewBox="0 0 24 24"
                      stroke-width="1.6"
                      :fill="row.favourite ? 'var(--color-accent)' : 'none'"
                      :stroke="row.favourite ? 'var(--color-accent)' : 'color-mix(in srgb, var(--color-text) 40%, transparent)'"
                    >
                      <path d="M12 2l3 6 6 .9-4.5 4.2 1 6-5.5-3-5.5 3 1-6L3 8.9 9 8z" stroke-linejoin="round" />
                    </svg>
                  </button>
                  <button class="btn btn-icon btn-secondary" :title="t.remove" :aria-label="t.remove" @click="removeRow(row)">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6">
                      <path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13" stroke-linecap="round" stroke-linejoin="round" />
                    </svg>
                  </button>
                </div>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div
        v-else
        style="border: 1px dashed var(--color-divider); border-radius: 14px; padding: 44.8px 22.4px; text-align: center; margin-top: 16.8px"
      >
        <div style="font-size: 17px; font-family: var(--font-heading); font-weight: var(--font-heading-weight)">{{ t.emptyTitle }}</div>
        <p style="font-size: 13.5px; color: color-mix(in srgb, var(--color-text) 60%, transparent); margin-top: 5.6px">{{ t.emptyBody }}</p>
        <a href="/" class="btn btn-primary" style="margin-top: 11.2px; text-decoration: none">{{ t.emptyCta }}</a>
      </div>
    </template>

    <!-- Collections -->
    <template v-else>
      <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 11.2px; margin-top: 16.8px">
        <div v-for="c in collections" :key="c.name" class="card elev-sm">
          <div class="card-title">{{ c.title }}</div>
          <div class="card-meta">{{ c.count }} {{ lang === 'fr' ? 'éléments' : 'items' }}</div>
        </div>

        <div class="card elev-sm" style="justify-content: center">
          <input
            v-model="newCollectionTitle"
            class="input"
            type="text"
            :placeholder="lang === 'fr' ? 'Nouvelle collection' : 'New collection'"
            @keyup.enter="addCollection"
          />
          <button class="btn btn-secondary" :disabled="creatingCollection || !newCollectionTitle.trim()" @click="addCollection">
            {{ lang === 'fr' ? '+ Nouvelle collection' : '+ New collection' }}
          </button>
        </div>
      </div>
    </template>
  </section>

  <AppFooter />
</template>

<style scoped>
@media (max-width: 560px) {
  .mh-col-optional {
    display: none;
  }
}
</style>
