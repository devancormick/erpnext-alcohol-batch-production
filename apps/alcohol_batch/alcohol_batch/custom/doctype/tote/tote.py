# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Tote(Document):
	def validate(self):
		"""Validate tote data"""
		if self.current_volume_liters and self.capacity_liters:
			if self.current_volume_liters > self.capacity_liters:
				frappe.throw("Current volume cannot exceed capacity")
	
	def on_update(self):
		"""Update last movement date"""
		if self.has_value_changed("location") or self.has_value_changed("current_batch"):
			self.last_movement_date = frappe.utils.now()
