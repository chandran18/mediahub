import frappe
from frappe import _

PAID_PLANS = ("Pro", "Business", "Enterprise")


def get_or_create_subscription(user=None):
	"""Stub billing: no real Stripe/Razorpay/PayPal wiring. This is the seam
	where a real payment provider's webhook would instead update the plan."""
	user = user or frappe.session.user
	if user == "Guest":
		return None

	name = frappe.db.get_value("MediaHub Subscription", {"user": user}, "name")
	if name:
		return frappe.get_doc("MediaHub Subscription", name)

	settings = frappe.get_single("MediaHub Settings")
	doc = frappe.get_doc(
		{
			"doctype": "MediaHub Subscription",
			"user": user,
			"plan": "Free",
			"ai_credits_total": settings.free_ai_credits or 15,
			"ai_credits_used": 0,
		}
	)
	doc.insert(ignore_permissions=True)
	return doc


@frappe.whitelist(allow_guest=True)
def get_subscription():
	sub = get_or_create_subscription()
	if not sub:
		return {"plan": "Guest", "ai_credits_total": 0, "ai_credits_used": 0, "is_ad_free": False}
	return {
		"plan": sub.plan,
		"ai_credits_total": sub.ai_credits_total,
		"ai_credits_used": sub.ai_credits_used,
		"is_ad_free": sub.plan in PAID_PLANS,
	}


@frappe.whitelist()
def change_plan(plan):
	if frappe.session.user == "Guest":
		frappe.throw(_("Please sign in to change your plan."), frappe.PermissionError)
	if plan not in ("Free", "Pro", "Business", "Enterprise"):
		frappe.throw(_("Unknown plan."))

	sub = get_or_create_subscription()
	sub.plan = plan
	sub.save(ignore_permissions=True)
	frappe.db.commit()
	return {"plan": sub.plan, "is_ad_free": sub.plan in PAID_PLANS}
