import ipaddress
import os
import re
import socket
from urllib.parse import urlparse

import frappe
from frappe import _
from frappe.rate_limiter import rate_limit

# The three canned Instagram personas from the design handoff's own prototype
# (which is 100% client-rendered and never calls a real API either). Used as
# the fallback whenever a real yt-dlp fetch isn't possible (private/deleted
# post, rate limit, login-gated content, or one of the fake demo "Try:" links).
MEDIA = {
	"reel": {
		"media_kind": "Reel",
		"author_name": "Camille Rousseau",
		"author_handle": "@camille.makes",
		"caption": "Three minutes of prep and this pasta carries a whole week of lunches. Full method in the caption.",
	},
	"carousel": {
		"media_kind": "Carousel",
		"author_name": "Oskar Lindqvist",
		"author_handle": "@oskar.builds",
		"caption": "Bench build, start to finish. Swipe for the joinery detail on slide four.",
	},
	"story": {
		"media_kind": "Story",
		"author_name": "Priya Raman",
		"author_handle": "@priya.ux",
		"caption": "Behind the scenes at the workshop — expires in 6 hours.",
	},
}

FORMAT_EXT = {"MP4": "mp4", "MP4-720": "mp4", "MP3": "mp3", "JPG": "jpg", "PNG": "png", "ZIP": "zip"}

PLATFORM_HOSTS = {
	"instagram": ("instagram.com",),
	"youtube": ("youtube.com", "youtu.be"),
	"facebook": ("facebook.com", "fb.watch"),
	"tiktok": ("tiktok.com",),
	"twitter": ("twitter.com", "x.com"),
	"vimeo": ("vimeo.com",),
	"pinterest": ("pinterest.com", "pin.it"),
	"reddit": ("reddit.com",),
	"dailymotion": ("dailymotion.com",),
	"soundcloud": ("soundcloud.com",),
	"threads": ("threads.net",),
}

# Anything that isn't one of the named platforms above still counts as a
# supported link as long as it's a real http(s) URL with a host — the
# "Website downloader" tool leans on yt-dlp's generic extractor, which can
# pull media out of an arbitrary page, not just the ~10 sites we name.
GENERIC_URL_RE = re.compile(r"^https?://[^\s/]+\.[^\s/]+", re.I)

# Real fetching (via yt-dlp, an unofficial scraper — no official API exists
# for any of these) is attempted for every platform. JPG/PNG/ZIP (still-image
# formats) stay stubbed — that's a materially different scraping problem from
# video/audio and out of scope for this pass.
REAL_FETCH_FORMATS = {"MP4", "MP4-720", "MP3"}


def detect_platform(url):
	low = (url or "").lower()
	for platform, hosts in PLATFORM_HOSTS.items():
		if any(h in low for h in hosts):
			return platform
	if GENERIC_URL_RE.match(url or ""):
		return "website"
	return None


def classify(url):
	"""Best-effort content-kind label from the URL shape alone (used for the
	Instagram stub persona and as a default media_kind before a real fetch's
	own info can refine it)."""
	platform = detect_platform(url)
	if platform == "instagram":
		if re.search(r"/p/", url, re.I):
			return "carousel"
		if re.search(r"stories", url, re.I):
			return "story"
		return "reel"
	if platform == "youtube":
		return "short" if "/shorts/" in url.lower() else "video"
	if platform == "soundcloud":
		return "audio"
	# facebook, tiktok, twitter, vimeo, pinterest, reddit, dailymotion,
	# threads, and any other site the generic downloader resolves.
	return "video"


KIND_LABELS = {
	"reel": "Reel",
	"carousel": "Carousel",
	"story": "Story",
	"video": "Video",
	"short": "Short",
	"audio": "Audio",
}


def is_safe_fetch_target(url):
	"""Reject URLs whose host resolves to a loopback/private/link-local/
	reserved address before yt-dlp ever touches them. Accepting a link from
	*any* website (see GENERIC_URL_RE above) means a caller fully controls
	the hostname — without this, they could point the fetcher at
	169.254.169.254 (cloud metadata), localhost, or an internal service and
	use this server as an open SSRF proxy. Only guards the initial hostname;
	a redirect mid-fetch to an internal address is not caught (yt-dlp's own
	redirect handling is out of scope here)."""
	try:
		hostname = urlparse(url).hostname
		if not hostname:
			return False
		for family, *_rest, sockaddr in socket.getaddrinfo(hostname, None):
			ip = ipaddress.ip_address(sockaddr[0])
			if ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_reserved or ip.is_multicast or ip.is_unspecified:
				return False
		return True
	except (socket.gaierror, UnicodeError, ValueError):
		return False


def _stub_media(url):
	kind_key = classify(url)
	platform = detect_platform(url)
	if platform == "instagram" and kind_key in MEDIA:
		return MEDIA[kind_key]
	return {
		"media_kind": KIND_LABELS.get(kind_key, "Video"),
		"author_name": "Demo creator",
		"author_handle": "@demo",
		"caption": "Sample content — this link couldn't be fetched for real (private, deleted, rate-limited, or unsupported).",
	}


def _real_media_dir():
	path = frappe.get_site_path("public", "files", "mediahub")
	os.makedirs(path, exist_ok=True)
	return path


def _real_video_path(doc_name):
	return os.path.join(_real_media_dir(), f"{doc_name}.mp4")


def _real_audio_path(doc_name):
	return os.path.join(_real_media_dir(), f"{doc_name}.mp3")


def _extract_meta(info):
	uploader = (info.get("uploader") or info.get("channel") or "").strip()
	handle = (info.get("channel") or info.get("uploader_id") or "").strip()
	caption = (info.get("description") or info.get("title") or "").strip().split("\n")[0]
	if len(caption) > 240:
		caption = caption[:237] + "…"
	kind = "short" if (info.get("duration") or 0) and (info.get("duration") or 999) <= 60 and "shorts" in (info.get("webpage_url") or "") else None
	return {
		"author_name": uploader or "Creator",
		"author_handle": f"@{handle}" if handle and not handle.startswith("@") else (handle or ""),
		"caption": caption or "(no caption)",
		"kind": kind,
	}


def _try_real_fetch(url, doc_name, format):
	"""Best-effort real fetch via yt-dlp, attempted for any supported link —
	the named platforms and, via yt-dlp's generic extractor, arbitrary
	websites too. Returns real metadata on success, or None to fall back to
	the stub.
	Never raises: private/deleted/login-gated/rate-limited content, or a
	fake demo link, should just silently fall back."""
	if format not in REAL_FETCH_FORMATS:
		return None
	if not is_safe_fetch_target(url):
		return None
	try:
		import yt_dlp
	except ImportError:
		return None

	is_audio = format == "MP3"
	if is_audio:
		dest = _real_audio_path(doc_name)
		outtmpl = dest[:-4] + ".%(ext)s"
		opts = {
			"format": "bestaudio/best",
			"outtmpl": outtmpl,
			"postprocessors": [{"key": "FFmpegExtractAudio", "preferredcodec": "mp3", "preferredquality": "192"}],
			"quiet": True,
			"no_warnings": True,
			"noplaylist": True,
			"max_filesize": 200 * 1024 * 1024,
			"socket_timeout": 25,
		}
	else:
		height = 1080 if format == "MP4" else 720
		dest = _real_video_path(doc_name)
		fmt = f"best[height<={height}][vcodec!=none][acodec!=none]/best[vcodec!=none][acodec!=none]/best"
		opts = {
			"format": fmt,
			"outtmpl": dest,
			"quiet": True,
			"no_warnings": True,
			"noplaylist": True,
			"max_filesize": 300 * 1024 * 1024,
			"socket_timeout": 25,
		}

	try:
		with yt_dlp.YoutubeDL(opts) as ydl:
			info = ydl.extract_info(url, download=True)
	except Exception as e:
		frappe.logger("mediahub_ai").info(f"yt-dlp real fetch skipped for {url}: {e}")
		return None

	if not os.path.exists(dest):
		return None

	meta = _extract_meta(info)
	platform = detect_platform(url)
	media_kind = KIND_LABELS.get(meta["kind"] or classify(url), "Video")
	if platform == "instagram" and (meta["kind"] or classify(url)) not in ("short",):
		media_kind = KIND_LABELS.get(classify(url), "Reel")

	return {
		"author_name": meta["author_name"],
		"author_handle": meta["author_handle"],
		"caption": meta["caption"],
		"media_kind": media_kind,
	}


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=20, seconds=60 * 60)
def create_download(url, format):
	url = (url or "").strip()
	platform = detect_platform(url)
	if not platform:
		frappe.throw(_("That doesn't look like a valid link. Paste a full https:// URL."))

	stub = _stub_media(url)
	doc = frappe.get_doc(
		{
			"doctype": "MediaHub Download",
			"user": frappe.session.user,
			"source_url": url,
			"media_kind": stub["media_kind"],
			"author_name": stub["author_name"],
			"author_handle": stub["author_handle"],
			"caption": stub["caption"],
			"format_label": format,
		}
	)
	doc.insert(ignore_permissions=True)

	real = _try_real_fetch(url, doc.name, format)
	if real:
		doc.author_name = real["author_name"]
		doc.author_handle = real["author_handle"]
		doc.caption = real["caption"]
		doc.media_kind = real["media_kind"]

	doc.file_url = f"/api/method/mediahub_ai.api.download.fetch_file?download={doc.name}"
	doc.save(ignore_permissions=True)
	frappe.db.commit()

	return {
		"name": doc.name,
		"media_kind": doc.media_kind,
		"author_name": doc.author_name,
		"author_handle": doc.author_handle,
		"caption": doc.caption,
		"format_label": doc.format_label,
		"file_download_url": doc.file_url,
		"is_real": bool(real),
	}


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=120, seconds=60 * 60)
def fetch_file(download):
	"""Streams the real downloaded file if one exists on disk for this
	record; otherwise streams a small placeholder file so the browser
	download UX is still genuinely end-to-end."""
	doc = frappe.get_doc("MediaHub Download", download)

	video_path = _real_video_path(doc.name)
	if os.path.exists(video_path):
		with open(video_path, "rb") as f:
			frappe.local.response.filename = f"mediahub-{doc.name}.mp4"
			frappe.local.response.filecontent = f.read()
			frappe.local.response.type = "download"
		return

	audio_path = _real_audio_path(doc.name)
	if os.path.exists(audio_path):
		with open(audio_path, "rb") as f:
			frappe.local.response.filename = f"mediahub-{doc.name}.mp3"
			frappe.local.response.filecontent = f.read()
			frappe.local.response.type = "download"
		return

	ext = FORMAT_EXT.get(doc.format_label, "bin")
	placeholder = (
		"MediaHub AI — placeholder file\n"
		"This build stubs this request (private/deleted content, login-gated, rate limit, "
		"still-image format, or a demo sample link).\n"
		f"Source URL: {doc.source_url}\n"
		f"Requested format: {doc.format_label}\n"
		f"Creator: {doc.author_name} ({doc.author_handle})\n"
	).encode("utf-8")

	frappe.local.response.filename = f"mediahub-{doc.name}.{ext}.txt"
	frappe.local.response.filecontent = placeholder
	frappe.local.response.type = "download"
