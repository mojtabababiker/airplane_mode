# Copyright (c) 2025, Mojtaba and contributors
# For license information, please see license.txt
import random

import frappe
from frappe.model.document import Document
from frappe.model.naming import getseries


class AirplaneTicket(Document):
    # def autoname(self):
    #     """Naming Expression: Name should be of the form: IndiGo-013-BLR-to-BOM-002 where IndiGo-013 is the airplane name, BLR is the code of the source airport and BOM is the code of the destination airport"""
    #     ticket_name = f"{self.flight}-{self.source_airport_code}-to-{self.destination_airport_code}-{getseries('TKT', 3)}"
    #     print(ticket_name)
    #     self.name = ticket_name
    def validate(self):
        """Calculate the total amount of the ticket based on the flight fees and the total add_ons utilities"""
        # filter add_ons to remove duplicates
        unique_add_ons = {add_on.item: add_on for add_on in self.add_ons}.values()

        self.add_ons = list(unique_add_ons)
        total_add_ons_fees = 0
        for add_on in self.add_ons:
            total_add_ons_fees += add_on.amount
        self.total_amount = self.flight_price + total_add_ons_fees

    def before_submit(self):
        if not self.status == "Boarded":
            frappe.throw("Only Boarded Airplane Tickets can be submitted")

    def before_insert(self):
        """Before inserting the document, set the Ticket Airplane Seat number randomly in the format:
        `21A` where 21 is the row number and A is the seat letter."""
        self.populate_seat_number()
        self.populate_gate_number()

    def populate_seat_number(self):
        """Populate the seat number randomly. following the format: `21A` where 21 is the row number and A is the seat letter."""
        seat_letters = ["A", "B", "C", "D", "E"]

        # TODO: Improve to include the airplane seating capacity
        flight = frappe.get_doc("Airplane Flight", self.flight)
        airplane = frappe.get_doc("Airplane", flight.airplane)
        airplane_capacity = airplane.capacity
        flight_current_tickets = frappe.get_all(
            "Airplane Ticket",
            filters={"flight": self.flight},
            fields=["seat"],
        )

        if len(flight_current_tickets) >= airplane_capacity:
            frappe.throw(
                "Number of tickets exceed the number of seats in the flight's airplane",
                title="No Seats Available",
            )
            return
        # TODO: Avoid assigning already assigned seats
        row_number = random.randint(
            1, (airplane_capacity // 4) + 1
        )  # Assuming 4 seats per row
        seat_letter = random.choice(seat_letters)
        self.seat = f"{row_number}{seat_letter}"

    def populate_gate_number(self):
        """Populate the gate number randomly. following the format: `G12` where G is the letter and 12 is the gate number."""
        if self.gate:
            return

        flight_gate = frappe.get_value("Airplane Flight", self.flight, "gate")
        if flight_gate:
            self.gate = flight_gate
            return

        # Assign a random gate if not already assigned
        gate_number = random.randint(1, 10)
        self.gate = f"G{gate_number}"
