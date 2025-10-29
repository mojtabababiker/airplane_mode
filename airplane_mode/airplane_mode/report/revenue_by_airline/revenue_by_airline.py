# Copyright (c) 2025, Mojtaba and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.query_builder import DocType
from frappe.query_builder.functions import Sum
from pypika import Order


def execute(filters: dict | None = None):
    """Return columns and data for the report.

    This is the main entry point for the report. It accepts the filters as a
    dictionary and should return columns and data. It is called by the framework
    every time the report is refreshed or a filter is updated.
    """
    columns = get_columns()
    data = get_data()
    chart = {
        "type": "donut",
        "data": {
            "labels": [row[0] for row in data],
            "datasets": [
                {
                    "name": _("Revenue by Airline"),
                    "values": [row[1] for row in data],
                }
            ],
        },
    }

    total_revenue_ = sum(d[1] for d in data)
    report_summary = [
        {
            "label": _("Total Revenue"),
            "value": total_revenue_,
            "indicator": "green" if total_revenue_ >= 0 else "red",
            "datatype": "Currency",
        }
    ]

    return columns, data, None, chart, report_summary


def get_columns() -> list[dict]:
    """Return columns for the report.

    One field definition per column, just like a DocType field definition.
    """
    return [
        {
            "label": _("Airline"),
            "fieldname": "airline",
            "fieldtype": "Link",
            "options": "Airline",
            "width": 240,
        },
        {
            "label": _("Revenue"),
            "fieldname": "revenue",
            "fieldtype": "Currency",
            "width": 150,
        },
    ]


def get_data() -> list[list]:
    """Return data for the report.

    The report data is a list of rows, with each row being a list of cell values.
    """

    AirplaneTicket = DocType("Airplane Ticket")
    AirplaneFlight = DocType("Airplane Flight")
    Airplane = DocType("Airplane")
    Airline = DocType("Airline")

    data = (
        frappe.qb.from_(AirplaneTicket)
        .join(AirplaneFlight)
        .on(AirplaneTicket.flight == AirplaneFlight.name)
        .join(Airplane)
        .on(AirplaneFlight.airplane == Airplane.name)
        .join(Airline)
        .on(Airplane.airline == Airline.name)
        .select(
            Airline.name.as_("airline"),
            Sum(AirplaneTicket.total_amount).as_("revenue"),
        )
        .groupby(Airline.name)
        .orderby(Sum(AirplaneTicket.total_amount), order=Order.desc)
        .orderby(Airline.name)
        .run(as_dict=True)
    )

    # print(data)
    rest_airlines = (
        frappe.qb.from_(Airline)
        .where(~Airline.name.isin([row.airline for row in data]))
        .orderby(Airline.name)
        .select(Airline.name)
        .run(as_dict=True)
    )
    return [[row.airline, row.revenue] for row in data] + [
        [row.name, 0] for row in rest_airlines
    ]
