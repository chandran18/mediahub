"""Per-slug copy used only for server-rendered <title>/meta/JSON-LD on the 5
SEO landing pages (www/<slug>.py + www/fr/<slug>.py). The full page body
copy (intro paragraphs, sidebar, etc.) lives client-side in
frontend/src/i18n/{en,fr}.js and is rendered by the seo.js Vue island —
this file only needs what search engines read out of the raw HTML head."""

SEO_PAGES = {
	"reel": {
		"route": "instagram-reel-downloader",
		"schema_types": ["HowTo", "FAQPage", "VideoObject"],
		"en": {
			"h1": "Instagram reel downloader",
			"description": "Paste a public reel URL and get the MP4 back at the resolution Instagram stored it in. No watermark, no re-encode, no app to install.",
			"how": [
				"Open the reel in the Instagram app or on the web and copy its link.",
				"Paste the link into the field and press Fetch.",
				"Choose MP4 at 1080p or 720p, confirm the rights notice, and download.",
			],
			"faqs": [
				{"q": "Will the reel keep its original quality?", "a": "Yes. The file is served as stored, usually 1080p. Nothing is re-compressed."},
				{"q": "Can I get just the audio?", "a": "Pick MP3 in the format list — the audio track is extracted at 320 kbps."},
				{"q": "Do private reels work?", "a": "No. Only public reels resolve."},
			],
		},
		"fr": {
			"h1": "Téléchargeur de reels Instagram",
			"description": "Collez l’URL d’un reel public et récupérez le MP4 à la résolution stockée par Instagram. Sans filigrane, sans réencodage, sans application à installer.",
			"how": [
				"Ouvrez le reel dans l’application ou sur le web et copiez son lien.",
				"Collez le lien dans le champ et appuyez sur Récupérer.",
				"Choisissez MP4 en 1080p ou 720p, confirmez la mention de droits, puis téléchargez.",
			],
			"faqs": [
				{"q": "Le reel garde-t-il sa qualité d’origine ?", "a": "Oui. Le fichier est servi tel qu’il est stocké, généralement en 1080p. Aucune recompression."},
				{"q": "Puis-je récupérer seulement l’audio ?", "a": "Choisissez MP3 dans la liste des formats — la piste audio est extraite en 320 kbps."},
				{"q": "Les reels privés fonctionnent-ils ?", "a": "Non. Seuls les reels publics fonctionnent."},
			],
		},
	},
	"story": {
		"route": "instagram-story-downloader",
		"schema_types": ["HowTo", "FAQPage"],
		"en": {
			"h1": "Instagram story downloader",
			"description": "Stories disappear after 24 hours. Paste the story link while it is live and the file is saved before it expires.",
			"how": [
				"Copy the story link from the share sheet or the profile URL.",
				"Paste it and press Fetch — the story must still be live.",
				"Pick MP4 or JPG and download before the 24-hour window closes.",
			],
			"faqs": [
				{"q": "Can I download an expired story?", "a": "No. Once Instagram removes it there is nothing left to resolve."},
				{"q": "Are highlights supported?", "a": "Yes — highlights stay available, so they can be fetched at any time."},
				{"q": "Will the account know?", "a": "This tool does not view the story on your behalf, so no view is recorded."},
			],
		},
		"fr": {
			"h1": "Téléchargeur de stories Instagram",
			"description": "Les stories disparaissent après 24 heures. Collez le lien pendant qu’elle est en ligne et le fichier est enregistré avant expiration.",
			"how": [
				"Copiez le lien de la story depuis le partage ou l’URL du profil.",
				"Collez-le et appuyez sur Récupérer — la story doit encore être en ligne.",
				"Choisissez MP4 ou JPG et téléchargez avant la fin des 24 heures.",
			],
			"faqs": [
				{"q": "Peut-on télécharger une story expirée ?", "a": "Non. Dès qu’Instagram la retire, il n’y a plus rien à récupérer."},
				{"q": "Les « à la une » sont-elles prises en charge ?", "a": "Oui — elles restent disponibles et peuvent être récupérées à tout moment."},
				{"q": "Le compte le saura-t-il ?", "a": "Cet outil ne visionne pas la story à votre place : aucune vue n’est enregistrée."},
			],
		},
	},
	"photo": {
		"route": "instagram-photo-downloader",
		"schema_types": ["HowTo", "FAQPage", "ImageObject"],
		"en": {
			"h1": "Instagram photo and carousel downloader",
			"description": "Single photos come back as JPG or PNG at full stored width, commonly 1440px on the long edge. Carousels arrive as one ZIP, numbered in order.",
			"how": [
				"Copy the post URL — the one that contains /p/.",
				"Paste it and press Fetch to see every image in the post.",
				"Choose JPG for the first image or ZIP for the whole carousel.",
			],
			"faqs": [
				{"q": "What resolution do photos come in?", "a": "Whatever the post stores, usually 1440px on the long edge."},
				{"q": "Are the carousel images in order?", "a": "Yes — files are numbered 01 upward inside the ZIP."},
				{"q": "Can I get PNG instead?", "a": "Yes, PNG is offered alongside JPG for single images."},
			],
		},
		"fr": {
			"h1": "Téléchargeur de photos et carrousels Instagram",
			"description": "Les photos seules reviennent en JPG ou PNG à la largeur stockée, souvent 1440 px. Les carrousels arrivent en un seul ZIP, numérotées dans l’ordre.",
			"how": [
				"Copiez l’URL de la publication — celle qui contient /p/.",
				"Collez-la et appuyez sur Récupérer pour voir toutes les images.",
				"Choisissez JPG pour la première image ou ZIP pour tout le carrousel.",
			],
			"faqs": [
				{"q": "Quelle résolution pour les photos ?", "a": "Celle de la publication, généralement 1440 px sur le grand côté."},
				{"q": "Les images du carrousel sont-elles dans l’ordre ?", "a": "Oui — les fichiers sont numérotés à partir de 01 dans le ZIP."},
				{"q": "Puis-je avoir du PNG ?", "a": "Oui, le PNG est proposé à côté du JPG pour les images seules."},
			],
		},
	},
	"audio": {
		"route": "instagram-audio-extractor",
		"schema_types": ["HowTo", "FAQPage", "AudioObject"],
		"en": {
			"h1": "Instagram audio and MP3 extractor",
			"description": "Pull the audio track out of any public reel or video post as an MP3 at 320 kbps — useful for transcription, sampling a voiceover, or studying a hook.",
			"how": [
				"Copy the reel or video post link.",
				"Paste it, press Fetch, then choose MP3 in the format list.",
				"Download, or send it straight to Transcript to get timed text.",
			],
			"faqs": [
				{"q": "What bitrate is the MP3?", "a": "320 kbps, converted from the source audio stream."},
				{"q": "Can I get a transcript at the same time?", "a": "Yes — the transcript tool runs on the same extracted audio."},
				{"q": "Is the music licensed to me?", "a": "No. Extraction does not grant you rights to the audio."},
			],
		},
		"fr": {
			"h1": "Extracteur audio et MP3 Instagram",
			"description": "Extrayez la piste audio de n’importe quel reel ou vidéo publique en MP3 320 kbps — utile pour transcrire, récupérer une voix off ou étudier une accroche.",
			"how": [
				"Copiez le lien du reel ou de la vidéo.",
				"Collez-le, appuyez sur Récupérer, puis choisissez MP3.",
				"Téléchargez, ou envoyez-le à Transcription pour un texte horodaté.",
			],
			"faqs": [
				{"q": "Quel débit pour le MP3 ?", "a": "320 kbps, converti depuis le flux audio source."},
				{"q": "Puis-je avoir la transcription en même temps ?", "a": "Oui — l’outil de transcription utilise le même audio extrait."},
				{"q": "La musique m’est-elle cédée ?", "a": "Non. L’extraction ne vous donne aucun droit sur l’audio."},
			],
		},
	},
	"profile": {
		"route": "instagram-profile-picture-downloader",
		"schema_types": ["HowTo", "FAQPage", "ImageObject"],
		"en": {
			"h1": "Instagram profile picture downloader",
			"description": "Instagram shows profile pictures small. Paste a public profile URL and the full-size original comes back as a JPG.",
			"how": [
				"Copy the profile URL, for example instagram.com/username.",
				"Paste it and press Fetch.",
				"Download the full-size JPG.",
			],
			"faqs": [
				{"q": "How large is the image?", "a": "The largest version stored, typically 320 to 1080px square."},
				{"q": "Do private accounts work?", "a": "No. Private profile pictures do not resolve."},
				{"q": "Can I use it commercially?", "a": "Not without the account owner’s permission."},
			],
		},
		"fr": {
			"h1": "Téléchargeur de photo de profil Instagram",
			"description": "Instagram affiche les photos de profil en petit. Collez l’URL d’un profil public et l’original pleine taille revient en JPG.",
			"how": [
				"Copiez l’URL du profil, par exemple instagram.com/nomdutilisateur.",
				"Collez-la et appuyez sur Récupérer.",
				"Téléchargez le JPG pleine taille.",
			],
			"faqs": [
				{"q": "Quelle taille fait l’image ?", "a": "La plus grande version stockée, généralement de 320 à 1080 px de côté."},
				{"q": "Les comptes privés fonctionnent-ils ?", "a": "Non. Les photos de profil privées ne fonctionnent pas."},
				{"q": "Usage commercial possible ?", "a": "Pas sans l’autorisation du titulaire du compte."},
			],
		},
	},
	"website": {
		"route": "website-downloader",
		"schema_types": ["HowTo", "FAQPage", "VideoObject"],
		"en": {
			"h1": "Download video, audio or images from any website",
			"description": "Not every link is Instagram. Paste a URL from TikTok, X, Vimeo, Reddit, or almost any page that embeds a video, and the same tool resolves it and serves the file from this site.",
			"how": [
				"Copy the page URL from any website.",
				"Paste it into the field and press Fetch.",
				"Pick a format and download — the file is served from this site, not the original host.",
			],
			"faqs": [
				{"q": "Does this work on any website?", "a": "Most pages that embed a standard video or audio player resolve. A handful of heavily protected or login-gated sites do not."},
				{"q": "Does the file come from the original site?", "a": "No — it is fetched once by our server and served from here, so the download never leaves this site."},
				{"q": "What if the link fails?", "a": "Private, deleted, login-gated or rate-limited pages fall back to a sample so you can still see how the tool behaves."},
			],
		},
		"fr": {
			"h1": "Téléchargez vidéo, audio ou images depuis n’importe quel site",
			"description": "Tous les liens ne viennent pas d’Instagram. Collez une URL de TikTok, X, Vimeo, Reddit, ou presque n’importe quelle page qui intègre une vidéo, et le même outil la résout et sert le fichier depuis ce site.",
			"how": [
				"Copiez l’URL de la page depuis n’importe quel site.",
				"Collez-la dans le champ et appuyez sur Récupérer.",
				"Choisissez un format et téléchargez — le fichier vient de ce site, pas du site d’origine.",
			],
			"faqs": [
				{"q": "Ça fonctionne sur n’importe quel site ?", "a": "La plupart des pages qui intègrent un lecteur vidéo ou audio standard fonctionnent. Quelques sites très protégés ne fonctionnent pas."},
				{"q": "Le fichier vient-il du site d’origine ?", "a": "Non — il est récupéré une fois par notre serveur puis servi depuis ici, donc le téléchargement ne quitte jamais ce site."},
				{"q": "Et si le lien échoue ?", "a": "Les pages privées, supprimées, avec connexion obligatoire ou limitées reviennent sur un exemple, pour voir quand même le comportement de l’outil."},
			],
		},
	},
}


def build_json_ld(slug):
	page = SEO_PAGES[slug]
	en = page["en"]
	blocks = []

	if "HowTo" in page["schema_types"]:
		blocks.append(
			{
				"@context": "https://schema.org",
				"@type": "HowTo",
				"name": en["h1"],
				"step": [{"@type": "HowToStep", "position": i + 1, "text": s} for i, s in enumerate(en["how"])],
			}
		)
	if "FAQPage" in page["schema_types"]:
		blocks.append(
			{
				"@context": "https://schema.org",
				"@type": "FAQPage",
				"mainEntity": [
					{
						"@type": "Question",
						"name": f["q"],
						"acceptedAnswer": {"@type": "Answer", "text": f["a"]},
					}
					for f in en["faqs"]
				],
			}
		)
	for extra in ("VideoObject", "ImageObject", "AudioObject"):
		if extra in page["schema_types"]:
			blocks.append({"@context": "https://schema.org", "@type": extra, "name": en["h1"]})

	return blocks


def build_home_json_ld():
	"""Organization + WebSite structured data for the homepage only — the one
	place search engines look for site-level identity rather than page-level
	HowTo/FAQ content. No logo/sameAs: this build has no real logo asset or
	social profile links yet, and fabricating either would just be inaccurate
	structured data (Google ignores or penalizes that more than omission)."""
	from mediahub_ai.utils.pages import site_url

	return [
		{
			"@context": "https://schema.org",
			"@type": "Organization",
			"name": "MediaHub AI",
			"url": site_url("/"),
		},
		{
			"@context": "https://schema.org",
			"@type": "WebSite",
			"name": "MediaHub AI",
			"url": site_url("/"),
		},
	]
