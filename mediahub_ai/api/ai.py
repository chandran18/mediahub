import frappe
from frappe import _
from frappe.rate_limiter import rate_limit

from mediahub_ai.api.billing import get_or_create_subscription

TOOLS = ("caption", "hashtags", "transcript", "summary", "blog", "translate")


def _stub_text(doc, tool, lang):
	"""No real LLM/transcription provider is wired up (no API key available
	for this build) — this generates clearly-labeled placeholder text from
	the download's own data so the AI panel's full UI/credit flow works
	end-to-end today and can be swapped for a real model call later."""
	author = doc.author_name or "the creator"
	handle = doc.author_handle or ""
	kind = (doc.media_kind or "Reel").lower()
	slug = (author.split() or ["creator"])[0].lower()

	if lang == "fr":
		texts = {
			"caption": f"Légende de démonstration pour le {kind} de {author} ({handle}). Contenu factice — branchez un vrai modèle IA ici pour un texte réel.",
			"hashtags": f"#{kind}s #demo #mediahubai #{slug} #contenufactice",
			"transcript": (
				f"00:00  Transcription factice pour ce {kind}.\n"
				"00:05  Remplacez ce texte par un vrai service de reconnaissance vocale.\n"
				"00:10  Fin de l'extrait de démonstration."
			),
			"summary": f"Résumé de démonstration d'un {kind} de {author}. Texte factice en attendant un vrai modèle IA.",
			"blog": (
				f"Brouillon d'article — le {kind} de {author}\n\n"
				"Ceci est un brouillon de démonstration généré sans IA réelle. Remplacez-le par un "
				"véritable appel à un modèle de langage utilisant la transcription ci-dessus."
			),
			"translate": f"Traduction de démonstration du {kind} de {author}. Remplacez ce texte par un vrai service de traduction.",
		}
	else:
		texts = {
			"caption": f"Placeholder caption for {author}'s {kind} ({handle}). Stub content — wire up a real LLM here for genuine output.",
			"hashtags": f"#{kind}s #demo #mediahubai #{slug} #placeholdercontent",
			"transcript": (
				f"00:00  Placeholder transcript for this {kind}.\n"
				"00:05  Swap this stub for a real speech-to-text service.\n"
				"00:10  End of demo excerpt."
			),
			"summary": f"Demo summary of a {kind} by {author}. Placeholder text until a real AI model is connected.",
			"blog": (
				f"Blog draft — {author}'s {kind}\n\n"
				"This is a demo draft generated without a real AI model. Replace it with an actual "
				"language-model call using the transcript above."
			),
			"translate": f"Demo translation of {author}'s {kind}. Replace this text with a real translation service.",
		}
	return texts.get(tool, texts["caption"])


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=30, seconds=60 * 60)
def generate(download, tool, lang="en"):
	if tool not in TOOLS:
		frappe.throw(_("Unknown tool."))
	lang = lang if lang in ("en", "fr") else "en"
	doc = frappe.get_doc("MediaHub Download", download)

	existing = frappe.db.get_value(
		"MediaHub AI Output", {"download": download, "tool": tool, "lang": lang}, "output_text"
	)
	if existing:
		return {"tool": tool, "lang": lang, "text": existing, "cached": True}

	sub = get_or_create_subscription()
	if sub and sub.plan == "Free" and (sub.ai_credits_used or 0) >= (sub.ai_credits_total or 0):
		frappe.throw(_("You are out of free AI credits this month. Upgrade to Pro for unlimited generations."))

	text = _stub_text(doc, tool, lang)
	frappe.get_doc(
		{
			"doctype": "MediaHub AI Output",
			"download": download,
			"tool": tool,
			"lang": lang,
			"output_text": text,
		}
	).insert(ignore_permissions=True)

	if sub and sub.plan == "Free":
		sub.ai_credits_used = (sub.ai_credits_used or 0) + 1
		sub.save(ignore_permissions=True)

	frappe.db.commit()
	return {"tool": tool, "lang": lang, "text": text, "cached": False}
