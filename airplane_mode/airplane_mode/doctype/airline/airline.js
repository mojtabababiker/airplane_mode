// Copyright (c) 2025, Mojtaba and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airline", {
	refresh(frm) {
		if (frm.doc.website) {
			frm.add_web_link(cur_frm.doc.website, "Visit Website");
		}
	},
});
