import frappe


@frappe.whitelist()
def get_stats():
	user = frappe.session.user
	download_names = frappe.get_all("MediaHub Download", filters={"user": user}, pluck="name")
	ai_generations = (
		frappe.db.count("MediaHub AI Output", {"download": ["in", download_names]}) if download_names else 0
	)
	return {
		"downloads": len(download_names),
		"favourites": frappe.db.count("MediaHub Download", {"user": user, "favourite": 1}),
		"ai_generations": ai_generations,
		"storage_used": "1.2 GB",
	}


@frappe.whitelist()
def get_collections():
	user = frappe.session.user
	collections = frappe.get_all("MediaHub Collection", filters={"user": user}, fields=["name", "title"])
	for c in collections:
		c["count"] = frappe.db.count("MediaHub Download", {"collection": c["name"]})
	return collections


@frappe.whitelist()
def create_collection(title):
	title = (title or "").strip()
	if not title:
		frappe.throw("Title is required.")
	doc = frappe.get_doc({"doctype": "MediaHub Collection", "title": title, "user": frappe.session.user})
	doc.insert(ignore_permissions=True)
	frappe.db.commit()
	return {"name": doc.name, "title": doc.title, "count": 0}
