from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="en",
		title="Instagram photo and carousel downloader — MediaHub AI",
		description="Single photos come back as JPG or PNG at full stored width, commonly 1440px on the long edge. Carousels arrive as one ZIP, numbered in order.",
		canonical_path="/instagram-photo-downloader",
		hreflang_paths={"en": "/instagram-photo-downloader", "fr": "/fr/instagram-photo-downloader"},
		json_ld=build_json_ld("photo"),
		mount_attrs={"data-seo-slug": "photo"},
	)
