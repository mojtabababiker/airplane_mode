// Copyright (c) 2025, Mojtaba and contributors
// For license information, please see license.txt

frappe.ui.form.on("Airplane Flight", {
	// refresh(frm) {},

	validate(frm) {
		return frm.trigger("validate_crew_members");
	},

	validate_crew_members(frm) {
		const uniqCrewMembers = frm.doc.crew_members.uniqBy((crew) => crew.member);

		if (uniqCrewMembers.length !== frm.doc.crew_members.length) {
			const message = `This Member is already in the flight crew`;
			frappe.msgprint({
				message,
				title: __("No Duplicated Entries Allowed"),
				indicator: "red",
			});
			frm.set_value("crew_members", uniqCrewMembers);
		}

		// console.log("Crew members validated:", crew_members);
	},
});

frappe.ui.form.on("Flight Member", {
	member(frm) {
		frm.trigger("validate_crew_members");
	},
});
