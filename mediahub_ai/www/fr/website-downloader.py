from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="fr",
		title="Téléchargeur de site web — vidéo, audio ou images depuis n’importe quel site | MediaHub AI",
		description="Collez une URL depuis presque n’importe quel site et récupérez la vidéo, l’audio ou l’image — servie depuis ce site, sans application à installer, sans redirection vers le site d’origine.",
		canonical_path="/fr/website-downloader",
		hreflang_paths={"en": "/website-downloader", "fr": "/fr/website-downloader"},
		json_ld=build_json_ld("website"),
		mount_attrs={"data-seo-slug": "website"},
	)
