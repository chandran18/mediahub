import re

import frappe
from frappe import _
from frappe.rate_limiter import rate_limit

from mediahub_ai.api.billing import get_or_create_subscription

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=10, seconds=60 * 60)
def sign_up(email, full_name, password):
	email = (email or "").strip().lower()
	full_name = (full_name or "").strip()

	if not EMAIL_RE.match(email):
		frappe.throw(_("Enter a valid email address."))
	if not full_name:
		frappe.throw(_("Name is required."))
	if not password or len(password) < 8:
		frappe.throw(_("Password must be at least 8 characters."))
	if frappe.db.exists("User", email):
		frappe.throw(_("An account with this email already exists."))

	user = frappe.get_doc(
		{
			"doctype": "User",
			"email": email,
			"first_name": full_name,
			"send_welcome_email": 0,
			"roles": [{"role": "MediaHub Customer"}],
		}
	)
	user.flags.no_welcome_mail = True
	user.insert(ignore_permissions=True)
	user.new_password = password
	user.save(ignore_permissions=True)

	get_or_create_subscription(email)
	frappe.db.commit()
	return {"email": email}


@frappe.whitelist(allow_guest=True)
@rate_limit(limit=60, seconds=60 * 60)
def oauth_login_url(provider, redirect_to="/dashboard"):
	"""Return the OAuth2 authorize URL for a configured Social Login Key
	(docname is frappe.scrub(provider_name), e.g. "google", "instagram") —
	or configured=False if that provider has no key set up yet, so the
	frontend can show an accurate message instead of a hardcoded stub.

	Deliberately server-side only: building Google/Meta's authorize URL
	needs client_id + a signed state token, and must never expose
	client_secret, so the frontend just redirects to whatever URL comes
	back rather than constructing one itself."""
	provider = frappe.scrub((provider or "").strip())
	key = frappe.db.get_value(
		"Social Login Key", provider, ["enable_social_login", "client_id"], as_dict=True
	)
	if not key or not key.enable_social_login or not key.client_id:
		return {"configured": False}

	from frappe.utils.oauth import get_oauth2_authorize_url

	return {"configured": True, "auth_url": get_oauth2_authorize_url(provider, redirect_to)}
