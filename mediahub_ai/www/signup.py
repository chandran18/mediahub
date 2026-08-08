from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="auth",
		lang="en",
		title="Create your free account — MediaHub AI",
		description="Create a free MediaHub AI account to keep permanent download history, collections and 15 AI credits a month.",
		canonical_path="/signup",
		hreflang_paths={"en": "/signup", "fr": "/fr/signup"},
		mount_attrs={"data-mode": "signup"},
	)
