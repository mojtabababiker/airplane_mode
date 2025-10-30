// Copyright (c) 2025, Mojtaba and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Ticket", {
	refresh(frm) {
		const setSeatDialog = new frappe.ui.Dialog({
			title: "Select Seat",
			fields: [
				{
					label: "Seat Number",
					fieldname: "seat_number",
					fieldtype: "Data",
				},
			],
			size: "small",
			primary_action_label: "Assign",
			primary_action(values) {
				const seatNumber = values.seat_number?.trim().toUpperCase();
				// console.log(values);
				if (!seatNumber || !/^\d{2}[A-E]$/.test(seatNumber)) {
					frappe.throw(
						`Seat Number Format Not Correct,\nfollowing the format: "21A" where 21 is the row number and A is the seat letter [A-E] typically`
					);
					return;
				}
				cur_frm.set_value("seat", seatNumber);
				// frappe.msgprint(`Seat ${seatNumber} assigned successfully!`);
				cur_frm.save();
				setSeatDialog.hide();
			},
		});

		const setGateDialog = new frappe.ui.Dialog({
			title: "Select Gate",
			fields: [
				{
					label: "Gate Number",
					fieldname: "gate_number",
					fieldtype: "Data",
				},
			],
			size: "small",
			primary_action_label: "Assign",
			primary_action(values) {
				const gateNumber = values.gate_number?.trim().toUpperCase();
				// console.log(values);
				cur_frm.set_value("gate", gateNumber);
				frappe.msgprint(`Ticket assigned to Gate ${gateNumber} successfully!`);
				cur_frm.save();
				setGateDialog.hide();
			},
		});

		frm.add_custom_button(
			"Assign Seat",
			() => {
				setSeatDialog.show();
			},
			"Actions"
		);

		frm.add_custom_button(
			"Assign Gate",
			() => {
				setGateDialog.show();
			},
			"Actions"
		);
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
