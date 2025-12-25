# Copyright (c) 2025, Mojtaba and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.model.naming import getseries


class Shop(Document):
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        airport: DF.Link
        is_active: DF.Check
        floor: DF.Int
        number: DF.Data
        area: DF.Float
        long: DF.Float
        width: DF.Float
        monthly_rent: DF.Currency

    def autoname(self):
        airport_code = frappe.get_value("Airport", self.airport, "code")
        self.name = f"Shop-{airport_code}-{getseries(f"sh-{airport_code}", 3)}"

    def before_insert(self):
        self.set_area()

    def set_area(self):
        """Calculate and set the shop area based on its dimensions."""
        self.area = self.long * self.width
