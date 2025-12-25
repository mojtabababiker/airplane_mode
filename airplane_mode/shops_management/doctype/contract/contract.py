# Copyright (c) 2025, Mojtaba and contributors
# For license information, please see license.txt


from datetime import date

# import frappe
from frappe.model.document import Document
from dateutil.relativedelta import relativedelta


class Contract(Document):
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        date_of_start: DF.Date
        date_of_expiry: DF.Date
        shop: DF.Link
        status: DF.Data

    def autoname(self):
        """Set the contract name based on shop and start date."""
        self.name = f"{self.shop}-{self.date_of_start.strftime('%Y%m%d')}"

    def before_insert(self):
        """Set the contract status to Active when creating a new contract."""
        self.set_duration()
        self.set_area()

    def set_duration(self):
        """Calculate and set the contract expiry date based on the start date and duration."""
        duration = relativedelta(self.date_of_expiry, self.date_of_start)

        years = duration.years
        months = duration.months
        days = duration.days
        self.duration = (
            f"{years} Years, {months} Months, {days} Days"
            if years or months
            else f"{days} Days"
        )
