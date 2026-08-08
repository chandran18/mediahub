from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="fr",
		title="Téléchargeur de stories Instagram — MediaHub AI",
		description="Les stories disparaissent après 24 heures. Collez le lien pendant qu’elle est en ligne et le fichier est enregistré avant expiration.",
		canonical_path="/fr/instagram-story-downloader",
		hreflang_paths={"en": "/instagram-story-downloader", "fr": "/fr/instagram-story-downloader"},
		json_ld=build_json_ld("story"),
		mount_attrs={"data-seo-slug": "story"},
	)
