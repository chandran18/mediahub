from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="auth",
		lang="fr",
		title="Créer un compte gratuit — MediaHub AI",
		description="Créez un compte gratuit MediaHub AI pour conserver un historique permanent, des collections et 15 crédits IA par mois.",
		canonical_path="/fr/signup",
		hreflang_paths={"en": "/signup", "fr": "/fr/signup"},
		mount_attrs={"data-mode": "signup"},
	)
