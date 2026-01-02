# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class BatchTraceability(Document):
	def validate(self):
		"""Validate batch traceability data"""
		if self.input_quantity and self.output_quantity:
			if self.output_quantity > self.input_quantity:
				frappe.throw("Output quantity cannot be greater than input quantity")
			
			self.calculated_loss = self.input_quantity - self.output_quantity
			if self.input_quantity > 0:
				self.loss_percentage = (self.calculated_loss / self.input_quantity) * 100
	
	def on_submit(self):
		"""Handle batch closure"""
		if self.status == "Closed":
			self.closed_date = frappe.utils.now()
			# Trigger final loss calculation
			self.calculate_final_loss()
	
	def calculate_final_loss(self):
		"""Calculate final loss when batch is closed"""
		if self.input_quantity and self.output_quantity:
			self.calculated_loss = self.input_quantity - self.output_quantity
			if self.input_quantity > 0:
				self.loss_percentage = (self.calculated_loss / self.input_quantity) * 100
			self.save()
