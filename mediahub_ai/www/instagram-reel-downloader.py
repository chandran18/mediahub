from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="en",
		title="Instagram reel downloader — MediaHub AI",
		description="Paste a public reel URL and get the MP4 back at the resolution Instagram stored it in. No watermark, no re-encode, no app to install.",
		canonical_path="/instagram-reel-downloader",
		hreflang_paths={"en": "/instagram-reel-downloader", "fr": "/fr/instagram-reel-downloader"},
		json_ld=build_json_ld("reel"),
		mount_attrs={"data-seo-slug": "reel"},
	)
