from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="pricing",
		lang="fr",
		title="Tarifs MediaHub AI — Formules Gratuite, Pro, Business et Enterprise",
		description="Les téléchargements restent gratuits. Vous payez seulement pour la couche IA et l’API — Gratuit, Pro 9€/mois, Business 29€/mois, ou Enterprise.",
		canonical_path="/fr/pricing",
		hreflang_paths={"en": "/pricing", "fr": "/fr/pricing"},
	)
