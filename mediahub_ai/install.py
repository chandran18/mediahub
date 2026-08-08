import frappe


def after_install():
	"""Idempotent: create the MediaHub Customer role and the MediaHub
	Settings singleton row on install (the DocTypes themselves sync
	automatically from mediahub_ai/mediahub_ai/doctype/*.json)."""
	if not frappe.db.exists("Role", "MediaHub Customer"):
		frappe.get_doc({"doctype": "Role", "role_name": "MediaHub Customer", "desk_access": 0}).insert(
			ignore_permissions=True
		)

	if not frappe.db.exists("MediaHub Settings", "MediaHub Settings"):
		frappe.get_doc({"doctype": "MediaHub Settings"}).insert(ignore_permissions=True)

	# Frappe serves /robots.txt from Website Settings.robots_txt, empty by
	# default (see frappe/www/robots.py) — only fill it in if nothing has
	# been configured yet, so a site-specific value set later is never
	# clobbered by a re-run of this (idempotent) install hook.
	if not frappe.db.get_single_value("Website Settings", "robots_txt"):
		site = frappe.utils.get_url().rstrip("/")
		frappe.db.set_single_value(
			"Website Settings",
			"robots_txt",
			"User-agent: *\nDisallow: /dashboard\nDisallow: /api/\nAllow: /\n\n" f"Sitemap: {site}/sitemap.xml\n",
		)

	frappe.db.commit()
