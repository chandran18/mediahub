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
		lang="en",
		title="Your library — MediaHub AI Dashboard",
		description="Everything you have fetched with MediaHub AI, with the formats you chose — history, favourites and collections.",
		canonical_path="/dashboard",
		hreflang_paths={"en": "/dashboard", "fr": "/fr/dashboard"},
		mount_attrs={"data-authed": "1"},
		noindex=True,
	)
