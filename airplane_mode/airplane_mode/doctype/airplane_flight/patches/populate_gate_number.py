import random
import frappe


def execute():
    flights = frappe.get_all(
        "Airplane Flight", fields=["name", "gate"], filters=[["docstatus", "=", "0"]]
    )

    for flight in flights:
        if flight.gate:
            continue

        gate = f"G{random.randint(1, 25)}"  # Assuming gate numbers range from G1 to G50
        frappe.db.set_value(
            "Airplane Flight",
            flight.name,
            "gate",
            gate,
            update_modified=False,
        )
    try:
        frappe.db.commit()
    except Exception as e:
        frappe.db.rollback()
        frappe.throw("Error Populating Flight Gate Numbers", e)
