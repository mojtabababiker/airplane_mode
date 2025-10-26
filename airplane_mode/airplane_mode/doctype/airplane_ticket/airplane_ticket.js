// Copyright (c) 2025, Mojtaba and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
	refresh(frm) {
		// frappe.show_alert(frm);
	},

	validate(frm) {
		return frm.trigger("filter_add_ons");
	},

	filter_add_ons(frm) {
		const uniqueAddOns = frm.doc.add_ons.uniqBy((d) => d.item);
		// console.log("Filtered Add-Ons:", uniqueAddOns.length);
		// console.log("OG Add-Ons:", frm.doc.add_ons.length);
		if (uniqueAddOns.length !== frm.doc.add_ons.length) {
			// some duplicate entry removed
			// frappe.("Duplicated Add Ons Items not allowed");
			frappe.msgprint({
				title: __("Error Adding Item"),
				indicator: "red",
				message: __("Duplicated Add Ons Items not allowed"),
			});
		}
		frm.set_value("add_ons", uniqueAddOns);
		return true;
	},
});

frappe.ui.form.on("Airplane Ticket Add-on Item", {
	// refresh(frm) {
	// 	// frappe.show_alert(frm);
	// },

	item(frm, cdt, cdn) {
		frm.trigger("filter_add_ons");
	},
});
