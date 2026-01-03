# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe


def get_context(context):
	"""Get context for mixing mobile page"""
	context.no_cache = 1
	context.show_sidebar = False
	context.show_search = False
	
	# Get available tanks
	context.available_tanks = frappe.get_all(
		"Tank",
		filters={"status": "Available"},
		fields=["name", "tank_identifier", "capacity_liters"]
	)
	
	return context
