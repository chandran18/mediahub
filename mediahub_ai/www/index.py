from mediahub_ai.seo_data import build_home_json_ld
from mediahub_ai.utils.pages import render_app_page


def get_context(context):
	render_app_page(
		context,
		entry="home",
		lang="en",
		title="MediaHub AI — Download Instagram Reels, Stories & Photos, Then Turn Them Into Text",
		description="Paste a public Instagram link and get the MP4, MP3, JPG or ZIP back at source quality, then turn it into captions, hashtags, transcripts and more.",
		canonical_path="/",
		hreflang_paths={"en": "/", "fr": "/fr"},
		json_ld=build_home_json_ld(),
	)
