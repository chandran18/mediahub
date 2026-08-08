from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="auth",
		lang="fr",
		title="Connexion — MediaHub AI",
		description="Connectez-vous à MediaHub AI pour retrouver votre historique, vos favoris, vos collections et vos crédits IA.",
		canonical_path="/fr/signin",
		hreflang_paths={"en": "/signin", "fr": "/fr/signin"},
		mount_attrs={"data-mode": "signin"},
	)
