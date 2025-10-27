import frappe
from frappe.website.utils import md_to_html


def get_context(context):
    context.features = [
        {
            "icon": "/assets/airplane_mode/images/feature-1.avif",
            "title": "Best Travel Deals, Anywhere",
        },
        {
            "icon": "/assets/airplane_mode/images/feature-2.avif",
            "title": "Thousands of Flights, Worldwide",
        },
        {
            "icon": "/assets/airplane_mode/images/feature-3.avif",
            "title": "Local Payments, Lower Fees",
        },
        {
            "icon": "/assets/airplane_mode/images/feature-4.avif",
            "title": "24/7 Customer Services Support",
        },
    ]

    airlines = frappe.get_all(
        "Airline",
        fields=["name", "about", "logo"],
        order_by="name asc",
        limit=3,
    )
    for airline in airlines:
        airline_about = airline["about"][:200]
        airline["about"] = md_to_html(airline_about)
        # print(airline["about"])

    open_flights = frappe.get_all(
        "Airplane Flight",
        fields=[
            "name",
            "route",
            "source_airport_code",
            "destination_airport_code",
            "date_of_departure",
            "duration",
            "airplane.airline as airline_name",
            # "airplane.airline.logo as airline_logo",
        ],
        filters={"status": "Scheduled", "is_published": 1},
        limit=6,
    )

    for flight in open_flights:
        airline_doc = frappe.get_doc("Airline", flight["airline_name"])
        flight["airline_logo"] = airline_doc.logo
        # print(flight["airline_logo"])

    print(open_flights)

    context.top_airlines = airlines
    context.upcoming_flights = open_flights
