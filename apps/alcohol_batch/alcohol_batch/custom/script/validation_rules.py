# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def validate_output_not_greater_than_input(doc, method):
	"""Hard-stop validation: Output cannot be greater than input"""
	if hasattr(doc, 'input_quantity') and hasattr(doc, 'output_quantity'):
		if doc.input_quantity and doc.output_quantity:
			if doc.output_quantity > doc.input_quantity:
				frappe.throw(_("Output quantity ({0}) cannot be greater than input quantity ({1})").format(
					doc.output_quantity, doc.input_quantity
				))


def validate_no_negative_loss(doc, method):
	"""Hard-stop validation: Loss cannot be negative"""
	if hasattr(doc, 'calculated_loss'):
		if doc.calculated_loss and doc.calculated_loss < 0:
			frappe.throw(_("Calculated loss cannot be negative"))


def validate_batch_state(doc, method):
	"""Hard-stop validation: Prevent invalid batch states"""
	if hasattr(doc, 'status'):
		if doc.status == "Closed":
			if hasattr(doc, 'input_quantity') and hasattr(doc, 'output_quantity'):
				if not doc.input_quantity or not doc.output_quantity:
					frappe.throw(_("Cannot close batch without input and output quantities"))


def validate_monthly_process_loss():
	"""Monthly validation of overall process loss within defined limits"""
	# This would be called via scheduled job
	# Check all batches closed in the last month
	# Calculate total loss percentage
	# Alert if outside acceptable range
	
	from frappe.utils import add_months, nowdate
	from datetime import datetime
	
	one_month_ago = add_months(nowdate(), -1)
	
	closed_batches = frappe.get_all(
		"Batch Traceability",
		filters={
			"status": "Closed",
			"closed_date": [">=", one_month_ago]
		},
		fields=["input_quantity", "output_quantity", "loss_percentage"]
	)
	
	if closed_batches:
		total_input = sum(batch.input_quantity or 0 for batch in closed_batches)
		total_output = sum(batch.output_quantity or 0 for batch in closed_batches)
		
		if total_input > 0:
			overall_loss_percentage = ((total_input - total_output) / total_input) * 100
			
			# Define acceptable loss limit (e.g., 5%)
			acceptable_loss_limit = 5.0
			
			if overall_loss_percentage > acceptable_loss_limit:
				frappe.log_error(
					f"Monthly process loss ({overall_loss_percentage:.2f}%) exceeds acceptable limit ({acceptable_loss_limit}%)",
					"Monthly Process Loss Validation"
				)
				# Could send email notification here
				return False
	
	return True
