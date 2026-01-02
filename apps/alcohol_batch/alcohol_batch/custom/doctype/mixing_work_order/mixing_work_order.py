# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MixingWorkOrder(Document):
	def validate(self):
		"""Validate mixing work order"""
		# Calculate ABV from density and temperature
		if self.density and self.temperature:
			self.calculated_abv = self.calculate_abv(self.density, self.temperature)
		
		# Validate output quantity
		if self.output_quantity_liters:
			total_input = sum(row.quantity_liters for row in self.input_batches)
			if self.output_quantity_liters > total_input + (self.dilution_water_liters or 0):
				frappe.throw("Output quantity cannot be greater than total input plus dilution water")
	
	def calculate_abv(self, density, temperature):
		"""Calculate ABV from density and temperature"""
		# Simplified ABV calculation formula
		# This is a placeholder - actual formula would be more complex
		# ABV = (density - water_density_at_temp) / alcohol_density_factor
		# For now, using a simplified approximation
		water_density = 0.9982 - (0.0002 * temperature)
		if density > water_density:
			abv = ((density - water_density) / 0.000789) * 100
			return min(max(abv, 0), 100)  # Clamp between 0 and 100
		return 0
	
	def on_submit(self):
		"""Handle work order completion"""
		if self.status == "Completed":
			if not self.end_time:
				self.end_time = frappe.utils.now()
			# Create batch traceability record
			self.create_batch_traceability()
	
	def create_batch_traceability(self):
		"""Create batch traceability record"""
		if self.batch_id:
			total_input = sum(row.quantity_liters for row in self.input_batches)
			traceability = frappe.get_doc({
				"doctype": "Batch Traceability",
				"batch_id": self.batch_id,
				"production_stage": "Mixing",
				"status": "Closed" if self.status == "Completed" else "In Progress",
				"input_quantity": total_input,
				"output_quantity": self.output_quantity_liters
			})
			traceability.insert()
			traceability.submit()
