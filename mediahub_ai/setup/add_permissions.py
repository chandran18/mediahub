"""Grant self-service (if_owner) access on Download/Collection to any
logged-in user, and read/create to Guest so the anonymous downloader flow
works. Run via:
    bench --site <site> execute mediahub_ai.setup.add_permissions.run
"""

import frappe


def _add_perm(doctype, role, **perm):
	dt = frappe.get_doc("DocType", doctype)
	for p in dt.permissions:
		if p.role == role and p.if_owner == perm.get("if_owner", 0):
			print(f"{doctype}: permission for {role} already present, skipping")
			return
	dt.append("permissions", {"role": role, **perm})
	dt.save(ignore_permissions=True)
	print(f"{doctype}: added permission for {role}")


def run():
	for doctype in ("MediaHub Download", "MediaHub Collection"):
		_add_perm(doctype, "All", read=1, write=1, create=1, delete=1, if_owner=1)
		_add_perm(doctype, "Guest", read=1, write=1, create=1, if_owner=1)
	frappe.db.commit()
	print("Permissions updated.")
