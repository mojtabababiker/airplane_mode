import frappe


def execute():
    """Patch to populate seat numbers for existing airplane tickets that do not have a seat assigned."""
    tickets = frappe.get_all(
        "Airplane Ticket",
        fields=["name", "seat"],
    )

    for ticket in tickets:
        if ticket.seat and len(ticket.seat) > 2:
            print(f"Ticket {ticket.name} is already set")
            continue
        frappe.db.set_value(
            "Airplane Ticket",
            ticket.name,
            "seat",
            ticket.populate_seat_number,
            update_modified=False,
        )

    try:
        frappe.db.commit()

    except Exception as e:
        frappe.db.rollback()
        frappe.throw("Error Populating Ticket Seat Number", e)
