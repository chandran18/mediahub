from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="fr",
		title="Extracteur audio et MP3 Instagram — MediaHub AI",
		description="Extrayez la piste audio de n’importe quel reel ou vidéo publique en MP3 320 kbps — utile pour transcrire, récupérer une voix off ou étudier une accroche.",
		canonical_path="/fr/instagram-audio-extractor",
		hreflang_paths={"en": "/instagram-audio-extractor", "fr": "/fr/instagram-audio-extractor"},
		json_ld=build_json_ld("audio"),
		mount_attrs={"data-seo-slug": "audio"},
	)
