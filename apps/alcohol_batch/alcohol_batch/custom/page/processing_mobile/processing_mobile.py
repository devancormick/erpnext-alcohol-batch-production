# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe


def get_context(context):
	"""Get context for processing mobile page"""
	context.no_cache = 1
	context.show_sidebar = False
	context.show_search = False
	
	# Get available totes
	context.available_totes = frappe.get_all(
		"Tote",
		filters={"status": "Available"},
		fields=["name", "tote_number", "capacity_liters"]
	)
	
	return context
