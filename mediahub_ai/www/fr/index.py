from mediahub_ai.seo_data import build_home_json_ld
from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="home",
		lang="fr",
		title="MediaHub AI — Téléchargez des reels, stories et photos Instagram, puis transformez-les en texte",
		description="Collez un lien Instagram public et récupérez le MP4, MP3, JPG ou ZIP à la qualité d’origine, puis transformez-le en légendes, hashtags, transcriptions et plus.",
		canonical_path="/fr",
		hreflang_paths={"en": "/", "fr": "/fr"},
		json_ld=build_home_json_ld(),
	)
