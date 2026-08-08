from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="fr",
		title="Téléchargeur de photo de profil Instagram — MediaHub AI",
		description="Instagram affiche les photos de profil en petit. Collez l’URL d’un profil public et l’original pleine taille revient en JPG.",
		canonical_path="/fr/instagram-profile-picture-downloader",
		hreflang_paths={"en": "/instagram-profile-picture-downloader", "fr": "/fr/instagram-profile-picture-downloader"},
		json_ld=build_json_ld("profile"),
		mount_attrs={"data-seo-slug": "profile"},
	)
