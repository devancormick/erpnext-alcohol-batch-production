# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe


def get_context(context):
	"""Get context for bottling mobile page"""
	context.no_cache = 1
	context.show_sidebar = False
	context.show_search = False
	
	# Get available SKUs
	context.available_skus = frappe.get_all(
		"Item",
		filters={"has_batch_no": 1},
		fields=["name", "item_name", "item_code"]
	)
	
	return context
