# Copyright (c) 2025, Mojtaba and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.naming import getseries


class Airplane(Document):
    def autoname(self):
        airline_name = frappe.get_value("Airline", self.airline, "name")
        series = getseries(f"{airline_name}", 3)
        self.name = f"{airline_name}-{series}"
