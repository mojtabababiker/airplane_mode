# Copyright (c) 2025, Frappe Technologies and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from frappe.model.naming import getseries


class Tenant(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        brand_logo: DF.AttachImage | None
        brand_name: DF.Data | None
        brief: DF.SmallText | None
        company_email: DF.Data
        company_phone: DF.Phone
        email: DF.Data
        full_name: DF.Data
        id_scan: DF.AttachImage | None
        is_active: DF.Check
        legal_name: DF.Data
        phone_number: DF.Phone | None
    # end: auto-generated types

    def autoname(self):
        """Naming Expression: TEN-00001 where TEN is the prefix and 00001 is a series number."""
        self.name = f"TEN-{getseries('Tenant', 5)}"
