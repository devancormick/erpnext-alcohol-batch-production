# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe
from .abv_calculations import (
	calculate_abv_from_density_temperature,
	calculate_alcohol_content,
	calculate_dilution_water
)


def auto_calculate_loss(doc, method):
	"""Automatically calculate loss when input and output quantities are provided"""
	if hasattr(doc, 'input_quantity') and hasattr(doc, 'output_quantity'):
		if doc.input_quantity and doc.output_quantity:
			loss = doc.input_quantity - doc.output_quantity
			loss_percentage = (loss / doc.input_quantity * 100) if doc.input_quantity > 0 else 0
			
			if hasattr(doc, 'calculated_loss'):
				doc.calculated_loss = loss
			if hasattr(doc, 'loss_percentage'):
				doc.loss_percentage = loss_percentage


def auto_calculate_abv(doc, method):
	"""Automatically calculate ABV from density and temperature"""
	if hasattr(doc, 'density') and hasattr(doc, 'temperature'):
		if doc.density and doc.temperature:
			abv = calculate_abv_from_density_temperature(doc.density, doc.temperature)
			if hasattr(doc, 'calculated_abv'):
				doc.calculated_abv = abv


def auto_calculate_dilution(doc, method):
	"""Automatically calculate dilution water required"""
	if hasattr(doc, 'current_volume') and hasattr(doc, 'current_abv') and hasattr(doc, 'target_abv'):
		if doc.current_volume and doc.current_abv and doc.target_abv:
			water = calculate_dilution_water(doc.current_volume, doc.current_abv, doc.target_abv)
			if hasattr(doc, 'dilution_water_liters'):
				doc.dilution_water_liters = water
