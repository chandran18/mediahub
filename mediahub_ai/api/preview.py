import frappe
from frappe.rate_limiter import rate_limit

from mediahub_ai.api.download import KIND_LABELS, _stub_media, classify, detect_platform, is_safe_fetch_target


def _stub(url):
	media = _stub_media(url)
	kind_key = classify(url)
	return {
		"media_kind": media["media_kind"],
		"author_name": media["author_name"],
		"author_handle": media["author_handle"],
		"caption": media["caption"],
		"duration": "0:34" if kind_key == "reel" else None,
		"thumbnail": None,
		"is_real": False,
	}


def _try_real_preview(url):
	"""Metadata-only yt-dlp lookup (download=False), attempted for any
	supported link — the named platforms and, via yt-dlp's generic
	extractor, arbitrary websites too — so the preview card shows real
	creator/caption/thumbnail before the user commits to a download. Falls
	back to the stub on any failure — private/deleted/login-gated content,
	rate limit, an unsupported page, or a fake demo link."""
	if not is_safe_fetch_target(url):
		return None
	try:
		import yt_dlp
	except ImportError:
		return None

	opts = {"quiet": True, "no_warnings": True, "noplaylist": True, "socket_timeout": 15, "skip_download": True}
	try:
		with yt_dlp.YoutubeDL(opts) as ydl:
			info = ydl.extract_info(url, download=False)
	except Exception as e:
		frappe.logger("mediahub_ai").info(f"yt-dlp preview skipped for {url}: {e}")
		return None

	uploader = (info.get("uploader") or info.get("channel") or "").strip()
	handle = (info.get("channel") or info.get("uploader_id") or "").strip()
	caption = (info.get("description") or info.get("title") or "").strip().split("\n")[0]
	if len(caption) > 240:
		caption = caption[:237] + "…"

	duration = info.get("duration")
	duration_label = None
	if duration:
		minutes, seconds = divmod(int(duration), 60)
		duration_label = f"{minutes}:{seconds:02d}"

	kind_key = classify(url)
	platform = detect_platform(url)
	if platform == "youtube" and duration and duration <= 60 and "/shorts/" in url.lower():
		kind_key = "short"

	return {
		"media_kind": KIND_LABELS.get(kind_key, "Video"),
		"author_name": uploader or "Creator",
		"author_handle": f"@{handle}" if handle and not handle.startswith("@") else (handle or ""),
		"caption": caption or "(no caption)",
		"duration": duration_label,
		"thumbnail": info.get("thumbnail"),
		"is_real": True,
	}


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=60, seconds=60 * 60)
def preview(url):
	url = (url or "").strip()
	if not detect_platform(url):
		frappe.throw("That doesn't look like a valid link. Paste a full https:// URL.")

	real = _try_real_preview(url)
	if real:
		return real
	return _stub(url)
