from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="en",
		title="Website downloader — download video, audio or images from any site | MediaHub AI",
		description="Paste a URL from almost any website and get the video, audio or image back — served from this site, no app to install, no redirect to the original host.",
		canonical_path="/website-downloader",
		hreflang_paths={"en": "/website-downloader", "fr": "/fr/website-downloader"},
		json_ld=build_json_ld("website"),
		mount_attrs={"data-seo-slug": "website"},
	)
