import functools
import json
import os

import frappe
import frappe.sessions

APP_PATH = frappe.get_app_path("mediahub_ai")
MANIFEST_CANDIDATES = (
	os.path.join(APP_PATH, "public", "frontend", ".vite", "manifest.json"),
	os.path.join(APP_PATH, "public", "frontend", "manifest.json"),
)
ASSET_BASE = "/assets/mediahub_ai/frontend/"
SITE_URL_FALLBACK = "http://mediahub.localhost:8000"


@functools.lru_cache(maxsize=1)
def _load_manifest():
	for path in MANIFEST_CANDIDATES:
		if os.path.exists(path):
			with open(path) as f:
				return json.load(f)
	return {}


def _entry_assets(entry):
	"""Look up the built <script>/<link> tags for one Vite entry, from the
	multi-entry build's manifest.json (see frontend/vite.config.js)."""
	manifest = _load_manifest()
	key = f"src/entries/{entry}.js"
	chunk = manifest.get(key)
	if not chunk:
		# Dev fallback / not-yet-built: nothing to inject, page will render
		# with an empty mount point.
		return ""

	# CSS for code-split imports (shared components like AppFooter/AdSlot)
	# lives on THOSE chunks' manifest entries, not the entry's own — walk the
	# full "imports" graph to collect every stylesheet the entry pulls in.
	seen_chunks, css_files = set(), []

	def collect(chunk_key):
		if chunk_key in seen_chunks:
			return
		seen_chunks.add(chunk_key)
		node = manifest.get(chunk_key)
		if not node:
			return
		for css in node.get("css", []):
			if css not in css_files:
				css_files.append(css)
		for imported in node.get("imports", []):
			collect(imported)

	collect(key)

	tags = [f'<link rel="stylesheet" href="{ASSET_BASE}{css}">' for css in css_files]
	tags.append(f'<script type="module" src="{ASSET_BASE}{chunk["file"]}"></script>')
	for imported in chunk.get("imports", []):
		imported_chunk = manifest.get(imported)
		if imported_chunk:
			tags.append(f'<link rel="modulepreload" href="{ASSET_BASE}{imported_chunk["file"]}">')
	return "\n".join(tags)


def site_url(path=""):
	base = frappe.utils.get_url() or SITE_URL_FALLBACK
	return base.rstrip("/") + path


def render_app_page(
	context,
	entry,
	lang="en",
	title=None,
	description=None,
	canonical_path=None,
	hreflang_paths=None,
	json_ld=None,
	mount_attrs=None,
	noindex=False,
):
	"""Shared page-shell helper: every MediaHub AI www page (Home, the 5 SEO
	pages, Pricing, Auth, Dashboard) calls this from its get_context() to set
	<title>/meta/canonical/hreflang/JSON-LD and mount the right Vue island.

	noindex=True adds a robots meta tag for pages that resolve but shouldn't
	be indexed (e.g. dashboard, which redirects guests to /signin anyway) —
	sitemap inclusion is separate and controlled by a module-level `sitemap`
	attribute on the page's own .py file (read by frappe.website.router)."""
	context.title = title or "MediaHub AI"
	context.metatags = {
		"description": description or "",
		"og:type": "website",
		"og:title": context.title,
		"og:site_name": "MediaHub AI",
		"og:locale": "fr_FR" if lang == "fr" else "en_US",
		"twitter:card": "summary",
		"twitter:title": context.title,
		"twitter:description": description or "",
	}
	if canonical_path:
		context.metatags["og:url"] = site_url(canonical_path)
	if noindex:
		context.metatags["robots"] = "noindex, nofollow"
	context.no_cache = 1

	head_parts = []
	if canonical_path:
		head_parts.append(f'<link rel="canonical" href="{site_url(canonical_path)}">')
	if hreflang_paths:
		for hl, hpath in hreflang_paths.items():
			head_parts.append(f'<link rel="alternate" hreflang="{hl}" href="{site_url(hpath)}">')
		default_path = hreflang_paths.get("en") or next(iter(hreflang_paths.values()))
		head_parts.append(f'<link rel="alternate" hreflang="x-default" href="{site_url(default_path)}">')
	if json_ld:
		for block in json_ld if isinstance(json_ld, list) else [json_ld]:
			head_parts.append(f'<script type="application/ld+json">{frappe.as_json(block)}</script>')
	head_parts.append(_entry_assets(entry))

	csrf_token = frappe.sessions.get_csrf_token()
	head_parts.append(f'<script>window.csrf_token = "{csrf_token}";</script>')

	context.head_include = "\n".join(head_parts)

	attrs = {"id": "app", "data-lang": lang}
	attrs.update(mount_attrs or {})
	attr_str = " ".join(f'{k}="{frappe.utils.escape_html(str(v))}"' for k, v in attrs.items())
	context.mount_html = f"<div {attr_str}></div>"

	return context
