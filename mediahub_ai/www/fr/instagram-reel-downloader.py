from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="fr",
		title="Téléchargeur de reels Instagram — MediaHub AI",
		description="Collez l’URL d’un reel public et récupérez le MP4 à la résolution stockée par Instagram. Sans filigrane, sans réencodage, sans application à installer.",
		canonical_path="/fr/instagram-reel-downloader",
		hreflang_paths={"en": "/instagram-reel-downloader", "fr": "/fr/instagram-reel-downloader"},
		json_ld=build_json_ld("reel"),
		mount_attrs={"data-seo-slug": "reel"},
	)
