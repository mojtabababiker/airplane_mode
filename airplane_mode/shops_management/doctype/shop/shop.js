// Copyright (c) 2025, Mojtaba and contributors
// For license information, please see license.txt

frappe.ui.form.on("Shop", {
	// refresh(frm) {

	// },

	long(frm) {
		frm.trigger("long_width_change");
	},

	width(frm) {
		frm.trigger("long_width_change");
	},

	long_width_change(frm) {
		if (frm.doc.long && frm.doc.width) {
			frm.set_value("area", frm.doc.long * frm.doc.width);
		}
	},
});
