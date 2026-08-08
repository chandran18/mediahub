"""One-off setup: create MediaHub AI's DocTypes, Role and default Settings.

Run once via:
    bench --site <site> execute mediahub_ai.setup.create_doctypes.run

Requires developer_mode=1 on the site so Frappe auto-exports the created
DocTypes to this app's doctype/ folders on disk.
"""

import frappe

MODULE = "MediaHub AI"


def _make_doctype(name, fields, permissions=None, **kwargs):
	if frappe.db.exists("DocType", name):
		print(f"DocType {name} already exists, skipping")
		return

	doctype = frappe.new_doc("DocType")
	doctype.name = name
	doctype.module = MODULE
	doctype.custom = 0
	doctype.fields = []
	for f in fields:
		doctype.append("fields", f)

	for perm in permissions or [{"role": "System Manager", "read": 1, "write": 1, "create": 1, "delete": 1, "report": 1, "export": 1, "share": 1, "print": 1, "email": 1}]:
		doctype.append("permissions", perm)

	for key, value in kwargs.items():
		setattr(doctype, key, value)

	doctype.insert(ignore_permissions=True)
	print(f"Created DocType {name}")


def create_role():
	if not frappe.db.exists("Role", "MediaHub Customer"):
		frappe.get_doc({
			"doctype": "Role",
			"role_name": "MediaHub Customer",
			"desk_access": 0,
		}).insert(ignore_permissions=True)
		print("Created Role MediaHub Customer")
	else:
		print("Role MediaHub Customer already exists, skipping")


def create_subscription():
	_make_doctype(
		"MediaHub Subscription",
		fields=[
			{"fieldname": "user", "fieldtype": "Link", "label": "User", "options": "User", "reqd": 1, "unique": 1, "in_list_view": 1},
			{"fieldname": "plan", "fieldtype": "Select", "label": "Plan", "options": "Free\nPro\nBusiness\nEnterprise", "default": "Free", "reqd": 1, "in_list_view": 1},
			{"fieldname": "status", "fieldtype": "Select", "label": "Status", "options": "Active\nCancelled", "default": "Active"},
			{"fieldname": "column_break_1", "fieldtype": "Column Break"},
			{"fieldname": "ai_credits_total", "fieldtype": "Int", "label": "AI Credits Total", "default": "15"},
			{"fieldname": "ai_credits_used", "fieldtype": "Int", "label": "AI Credits Used", "default": "0"},
			{"fieldname": "renews_on", "fieldtype": "Date", "label": "Renews On"},
		],
		autoname="field:user",
		title_field="user",
	)


def create_collection():
	_make_doctype(
		"MediaHub Collection",
		fields=[
			{"fieldname": "title", "fieldtype": "Data", "label": "Title", "reqd": 1, "in_list_view": 1},
			{"fieldname": "user", "fieldtype": "Link", "label": "User", "options": "User", "reqd": 1, "in_list_view": 1},
		],
		autoname="format:COLL-{#####}",
		title_field="title",
	)


def create_download():
	_make_doctype(
		"MediaHub Download",
		fields=[
			{"fieldname": "user", "fieldtype": "Link", "label": "User", "options": "User", "reqd": 1, "in_list_view": 1, "in_standard_filter": 1},
			{"fieldname": "source_url", "fieldtype": "Data", "label": "Source URL", "reqd": 1},
			{"fieldname": "media_kind", "fieldtype": "Select", "label": "Media Kind", "options": "Reel\nStory\nCarousel\nAudio\nProfile Picture", "in_list_view": 1, "in_standard_filter": 1},
			{"fieldname": "author_name", "fieldtype": "Data", "label": "Author Name", "in_list_view": 1},
			{"fieldname": "author_handle", "fieldtype": "Data", "label": "Author Handle"},
			{"fieldname": "column_break_1", "fieldtype": "Column Break"},
			{"fieldname": "caption", "fieldtype": "Small Text", "label": "Caption"},
			{"fieldname": "format_label", "fieldtype": "Data", "label": "Format", "in_list_view": 1},
			{"fieldname": "favourite", "fieldtype": "Check", "label": "Favourite", "in_list_view": 1, "in_standard_filter": 1},
			{"fieldname": "collection", "fieldtype": "Link", "label": "Collection", "options": "MediaHub Collection", "in_standard_filter": 1},
			{"fieldname": "file_url", "fieldtype": "Data", "label": "File URL"},
		],
		autoname="hash",
		sort_field="creation",
		sort_order="DESC",
	)


def create_ai_output():
	_make_doctype(
		"MediaHub AI Output",
		fields=[
			{"fieldname": "download", "fieldtype": "Link", "label": "Download", "options": "MediaHub Download", "reqd": 1, "in_list_view": 1, "in_standard_filter": 1},
			{"fieldname": "tool", "fieldtype": "Select", "label": "Tool", "options": "caption\nhashtags\ntranscript\nsummary\nblog\ntranslate", "reqd": 1, "in_list_view": 1, "in_standard_filter": 1},
			{"fieldname": "lang", "fieldtype": "Select", "label": "Language", "options": "en\nfr", "default": "en", "in_standard_filter": 1},
			{"fieldname": "output_text", "fieldtype": "Long Text", "label": "Output Text"},
		],
		autoname="hash",
	)


def create_settings():
	if frappe.db.exists("DocType", "MediaHub Settings"):
		print("DocType MediaHub Settings already exists, skipping")
	else:
		_make_doctype(
			"MediaHub Settings",
			fields=[
				{"fieldname": "free_ai_credits", "fieldtype": "Int", "label": "Free Plan AI Credits", "default": "15"},
				{"fieldname": "ads_enabled", "fieldtype": "Check", "label": "Ads Enabled", "default": "1"},
			],
			issingle=1,
		)

	if not frappe.db.exists("MediaHub Settings", "MediaHub Settings"):
		frappe.get_doc({"doctype": "MediaHub Settings"}).insert(ignore_permissions=True)


def run():
	create_role()
	create_subscription()
	create_collection()
	create_download()
	create_ai_output()
	create_settings()
	frappe.db.commit()
	print("MediaHub AI setup complete.")
