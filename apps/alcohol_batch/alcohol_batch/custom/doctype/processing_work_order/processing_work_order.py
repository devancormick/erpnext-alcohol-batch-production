# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ProcessingWorkOrder(Document):
	def validate(self):
		"""Validate processing work order"""
		if self.output_quantity_liters and self.input_quantity_liters:
			if self.output_quantity_liters > self.input_quantity_liters:
				frappe.throw("Output quantity cannot be greater than input quantity")
	
	def on_submit(self):
		"""Handle work order completion"""
		if self.status == "Completed":
			if not self.end_time:
				self.end_time = frappe.utils.now()
			# Create batch traceability record
			self.create_batch_traceability()
	
	def create_batch_traceability(self):
		"""Create batch traceability record"""
		if self.batch_id and self.output_batch:
			traceability = frappe.get_doc({
				"doctype": "Batch Traceability",
				"batch_id": self.output_batch,
				"parent_batch": self.batch_id,
				"production_stage": "Processing",
				"status": "Closed" if self.status == "Completed" else "In Progress",
				"input_quantity": self.input_quantity_liters,
				"output_quantity": self.output_quantity_liters
			})
			traceability.insert()
			traceability.submit()
