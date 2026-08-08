from mediahub_ai.utils.pages import render_app_page
from mediahub_ai.seo_data import build_json_ld


def get_context(context):
	render_app_page(
		context,
		entry="seo",
		lang="en",
		title="Instagram audio and MP3 extractor — MediaHub AI",
		description="Pull the audio track out of any public reel or video post as an MP3 at 320 kbps — useful for transcription, sampling a voiceover, or studying a hook.",
		canonical_path="/instagram-audio-extractor",
		hreflang_paths={"en": "/instagram-audio-extractor", "fr": "/fr/instagram-audio-extractor"},
		json_ld=build_json_ld("audio"),
		mount_attrs={"data-seo-slug": "audio"},
	)
