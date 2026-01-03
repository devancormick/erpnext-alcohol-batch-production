# Copyright (c) 2026, devancormick and contributors
# For license information, please see license.txt

import frappe


def calculate_abv_from_density_temperature(density, temperature):
	"""
	Calculate ABV (Alcohol By Volume) from density and temperature.
	
	Args:
		density: Density in g/mL
		temperature: Temperature in Celsius
		
	Returns:
		ABV percentage (0-100)
	"""
	# Water density at given temperature (approximation)
	# More accurate formula: water_density = 0.9998395 + (6.7914e-5 * temp) - (9.0894e-6 * temp^2) + ...
	water_density = 0.9982 - (0.0002 * temperature)
	
	# Alcohol density factor (simplified)
	# Pure ethanol density at 20°C is approximately 0.789 g/mL
	alcohol_density_factor = 0.000789
	
	if density <= water_density:
		return 0.0
	
	# Calculate ABV using density difference
	# This is a simplified calculation - actual formula would be more complex
	density_difference = density - water_density
	abv = (density_difference / alcohol_density_factor) * 100
	
	# Clamp between 0 and 100
	return max(0.0, min(100.0, abv))


def calculate_alcohol_content(volume_liters, abv_percentage):
	"""
	Calculate absolute alcohol content from volume and ABV.
	
	Args:
		volume_liters: Volume in liters
		abv_percentage: ABV percentage
		
	Returns:
		Absolute alcohol content in liters
	"""
	return volume_liters * (abv_percentage / 100.0)


def calculate_dilution_water(current_volume, current_abv, target_abv):
	"""
	Calculate required dilution water to achieve target ABV.
	
	Args:
		current_volume: Current volume in liters
		current_abv: Current ABV percentage
		target_abv: Target ABV percentage
		
	Returns:
		Required water volume in liters
	"""
	if target_abv >= current_abv:
		return 0.0
	
	if target_abv == 0:
		return float('inf')  # Cannot dilute to 0% ABV
	
	# Formula: target_abv = (current_abv * current_volume) / (current_volume + water_volume)
	# Solving for water_volume:
	# water_volume = (current_abv * current_volume / target_abv) - current_volume
	
	required_water = ((current_abv * current_volume) / target_abv) - current_volume
	
	return max(0.0, required_water)
