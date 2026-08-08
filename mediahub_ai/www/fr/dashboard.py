from mediahub_ai.utils.pages import render_app_page


import frappe

# Per-user data behind a login redirect — never worth indexing or crawling.
sitemap = 0


def get_context(context):
	if frappe.session.user == "Guest":
		frappe.local.flags.redirect_location = "/signin"
		raise frappe.Redirect

	render_app_page(
		context,
		entry="dashboard",
		lang="fr",
		title="Votre bibliothèque — Tableau de bord MediaHub AI",
		description="Tout ce que vous avez récupéré avec MediaHub AI, avec les formats choisis — historique, favoris et collections.",
		canonical_path="/fr/dashboard",
		hreflang_paths={"en": "/dashboard", "fr": "/fr/dashboard"},
		mount_attrs={"data-authed": "1"},
		noindex=True,
	)
