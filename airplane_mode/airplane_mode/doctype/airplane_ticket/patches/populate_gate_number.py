import frappe


def execute():
    tickets = frappe.get_all(
        "Airplane Ticket",
        fields=["name", "flight", "gate"],
        filters=[["docstatus", "=", 0]],  # get only draft tickets
    )

    for ticket in tickets:
        if ticket.gate:
            print(f"Ticket {ticket.name} already has a gate assigned")
            continue

        flight_gate = frappe.get_value("Airplane Flight", ticket.flight, "gate")
        if flight_gate:
            frappe.db.set_value(
                "Airplane Ticket",
                ticket.name,
                "gate",
                flight_gate,
                update_modified=False,
            )
            print(f"Assigned gate {flight_gate} to ticket {ticket.name}")

    try:
        frappe.db.commit()
    except Exception as e:
        frappe.db.rollback()
        frappe.throw("Error Populating Ticket Gate Numbers", e)
