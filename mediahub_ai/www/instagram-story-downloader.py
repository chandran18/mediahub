from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="en",
		title="Instagram story downloader — MediaHub AI",
		description="Stories disappear after 24 hours. Paste the story link while it is live and the file is saved before it expires.",
		canonical_path="/instagram-story-downloader",
		hreflang_paths={"en": "/instagram-story-downloader", "fr": "/fr/instagram-story-downloader"},
		json_ld=build_json_ld("story"),
		mount_attrs={"data-seo-slug": "story"},
	)
