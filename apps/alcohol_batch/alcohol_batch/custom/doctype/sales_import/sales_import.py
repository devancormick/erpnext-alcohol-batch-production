# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
import csv
import io
from frappe.model.document import Document


class SalesImport(Document):
	def validate(self):
		"""Validate sales import"""
		if self.csv_file and self.status == "Draft":
			self.process_csv()
	
	def process_csv(self):
		"""Process CSV file and populate sales_data"""
		if not self.csv_file:
			return
		
		file_path = frappe.get_doc("File", {"file_url": self.csv_file}).get_full_path()
		
		try:
			with open(file_path, 'r', encoding='utf-8') as csvfile:
				reader = csv.DictReader(csvfile)
				self.sales_data = []
				
				for row in reader:
					self.append("sales_data", {
						"sku": row.get("SKU", ""),
						"quantity": float(row.get("Quantity", 0)),
						"amount": float(row.get("Amount", 0)),
						"date": row.get("Date", "")
					})
				
				self.imported_records = len(self.sales_data)
				self.status = "Processing"
		
		except Exception as e:
			frappe.log_error(f"Error processing CSV: {str(e)}", "Sales Import Error")
			self.status = "Error"
			frappe.throw(f"Error processing CSV file: {str(e)}")
	
	def on_submit(self):
		"""Handle sales import submission"""
		if self.status == "Processing":
			# Create sales records or update inventory
			self.create_sales_records()
			self.status = "Completed"
	
	def create_sales_records(self):
		"""Create sales records from imported data"""
		for item in self.sales_data:
			# Create delivery note or sales invoice based on requirements
			# This is a placeholder - actual implementation would depend on ERPNext setup
			pass
