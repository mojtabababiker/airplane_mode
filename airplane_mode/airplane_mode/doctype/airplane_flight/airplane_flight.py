# Copyright (c) 2025, Mojtaba and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator
from frappe.model.naming import getseries
from frappe.utils import nowdate, formatdate


class AirplaneFlight(WebsiteGenerator):
    def autoname(self):
        """IndiGo-001-06-2023-00001 where IndiGo-001 is the Airplane name and 06-2023 are the month and year when this document is created."""
        prefix = f"{self.airplane}-"
        date_part = formatdate(nowdate(), "mm-yyyy")
        suffix = getseries("Airplane Flight", 5)
        self.name = f"{prefix}{date_part}-{suffix}"

    def before_submit(self):
        """Change the status of the airplane flight to completed"""
        self.status = "Completed"
        # submit all the airplane tickets linked to this airplane flight -only the marked as boarded ones-
        tickets = frappe.get_all(
            "Airplane Ticket", filters={"flight": self.name, "status": "Boarded"}
        )
        try:
            for ticket in tickets:
                ticket_doc = frappe.get_doc("Airplane Ticket", ticket.name)
                ticket_doc.submit()
        except Exception as e:
            frappe.throw(f"Error submitting airplane ticket {ticket.name}: {str(e)}")

    def get_duration(self):
        """Calculate the duration of the flight in hours and minutes."""
        hours: float = self.duration // 3600
        minutes: float = (self.duration % 3600) // 60
        print(self.duration)
        return f"{int(hours)}h {int(minutes)}m"
