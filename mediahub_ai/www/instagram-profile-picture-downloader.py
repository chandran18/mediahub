from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="en",
		title="Instagram profile picture downloader — MediaHub AI",
		description="Instagram shows profile pictures small. Paste a public profile URL and the full-size original comes back as a JPG.",
		canonical_path="/instagram-profile-picture-downloader",
		hreflang_paths={"en": "/instagram-profile-picture-downloader", "fr": "/fr/instagram-profile-picture-downloader"},
		json_ld=build_json_ld("profile"),
		mount_attrs={"data-seo-slug": "profile"},
	)
