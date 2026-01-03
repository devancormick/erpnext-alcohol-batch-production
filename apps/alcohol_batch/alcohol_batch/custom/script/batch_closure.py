# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from frappe.utils import now


def trigger_batch_closure_loss_calculation(doc, method):
	"""Trigger final loss calculation when batch is closed"""
	if hasattr(doc, 'status') and doc.status == "Closed":
		if not hasattr(doc, 'closed_date') or not doc.closed_date:
			doc.closed_date = now()
		
		# Calculate final loss
		if hasattr(doc, 'input_quantity') and hasattr(doc, 'output_quantity'):
			if doc.input_quantity and doc.output_quantity:
				loss = doc.input_quantity - doc.output_quantity
				loss_percentage = (loss / doc.input_quantity * 100) if doc.input_quantity > 0 else 0
				
				if hasattr(doc, 'calculated_loss'):
					doc.calculated_loss = loss
				if hasattr(doc, 'loss_percentage'):
					doc.loss_percentage = loss_percentage
				
				# Update all related work orders
				update_related_work_orders(doc)


def update_related_work_orders(batch_doc):
	"""Update related work orders when batch is closed"""
	batch_id = batch_doc.batch_id if hasattr(batch_doc, 'batch_id') else batch_doc.name
	
	# Update processing work orders
	processing_orders = frappe.get_all(
		"Processing Work Order",
		filters={"batch_id": batch_id},
		fields=["name"]
	)
	
	for order in processing_orders:
		frappe.db.set_value("Processing Work Order", order.name, "status", "Completed")
	
	# Update mixing work orders
	mixing_orders = frappe.get_all(
		"Mixing Work Order",
		filters={"batch_id": batch_id},
		fields=["name"]
	)
	
	for order in mixing_orders:
		frappe.db.set_value("Mixing Work Order", order.name, "status", "Completed")
	
	# Update bottling work orders
	bottling_orders = frappe.get_all(
		"Bottling Work Order",
		filters={"batch_id": batch_id},
		fields=["name"]
	)
	
	for order in bottling_orders:
		frappe.db.set_value("Bottling Work Order", order.name, "status", "Completed")
