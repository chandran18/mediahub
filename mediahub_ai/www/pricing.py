from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="pricing",
		lang="en",
		title="MediaHub AI Pricing — Free, Pro, Business & Enterprise Plans",
		description="Downloads stay free. Pay only when you want the AI layer and the API — Free, Pro €9/mo, Business €29/mo, or Enterprise.",
		canonical_path="/pricing",
		hreflang_paths={"en": "/pricing", "fr": "/fr/pricing"},
	)
