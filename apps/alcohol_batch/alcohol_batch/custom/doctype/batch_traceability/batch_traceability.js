// Copyright (c) 2026, devancormick and contributors
// For license information, please see license.txt

frappe.ui.form.on('Batch Traceability', {
	refresh: function(frm) {
		// Add custom buttons or actions
		if (frm.doc.status === 'Open' || frm.doc.status === 'In Progress') {
			frm.add_custom_button(__('Close Batch'), function() {
				frappe.confirm(
					__('Are you sure you want to close this batch? This will trigger final loss calculation.'),
					function() {
						frm.set_value('status', 'Closed');
						frm.save();
					}
				);
			});
		}
	},
	
	input_quantity: function(frm) {
		frm.trigger('calculate_loss');
	},
	
	output_quantity: function(frm) {
		frm.trigger('calculate_loss');
	},
	
	calculate_loss: function(frm) {
		if (frm.doc.input_quantity && frm.doc.output_quantity) {
			if (frm.doc.output_quantity > frm.doc.input_quantity) {
				frappe.msgprint({
					title: __('Validation Error'),
					message: __('Output quantity cannot be greater than input quantity'),
					indicator: 'red'
				});
				return;
			}
			
			const loss = frm.doc.input_quantity - frm.doc.output_quantity;
			const lossPercentage = frm.doc.input_quantity > 0 
				? (loss / frm.doc.input_quantity) * 100 
				: 0;
			
			frm.set_value('calculated_loss', loss);
			frm.set_value('loss_percentage', lossPercentage);
		}
	}
});
