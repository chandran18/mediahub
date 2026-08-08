from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="fr",
		title="Téléchargeur de photos et carrousels Instagram — MediaHub AI",
		description="Les photos seules reviennent en JPG ou PNG à la largeur stockée, souvent 1440 px. Les carrousels arrivent en un seul ZIP, numérotées dans l’ordre.",
		canonical_path="/fr/instagram-photo-downloader",
		hreflang_paths={"en": "/instagram-photo-downloader", "fr": "/fr/instagram-photo-downloader"},
		json_ld=build_json_ld("photo"),
		mount_attrs={"data-seo-slug": "photo"},
	)
