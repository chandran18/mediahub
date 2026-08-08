from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="auth",
		lang="en",
		title="Sign in — MediaHub AI",
		description="Sign in to MediaHub AI to access your download history, favourites, collections and AI credits.",
		canonical_path="/signin",
		hreflang_paths={"en": "/signin", "fr": "/fr/signin"},
		mount_attrs={"data-mode": "signin"},
	)
