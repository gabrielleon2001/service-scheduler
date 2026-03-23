"""
Appointment management module.
Functions to book, view, update, and cancel service appointments.
"""

import database
import customers
import vehicles


# Common service types at a dealership
SERVICE_TYPES = [
    "Oil Change",
    "Tire Rotation",
    "Brake Inspection",
    "Engine Diagnostic",
    "Transmission Service",
    "Battery Replacement",
    "AC Repair",
    "General Maintenance",
    "Recall Service",
    "Other"
]


def book_appointment():
    """Book a new service appointment."""
    print("\n--- Book New Appointment ---")

    # Step 1: Find the customer
    search = input("Search customer by name or phone: ").strip()
    if not search:
        print("Please enter a search term.")
        return

    results = customers.search_customer(search)
    if not results:
        print("No customers found. Please add the customer first.")
        return

    print(f"\n{'ID':<5} {'Name':<25} {'Phone':<15}")
    print("-" * 45)
    for row in results:
        name = f"{row['first_name']} {row['last_name']}"
        print(f"{row['id']:<5} {name:<25} {row['phone']:<15}")

    customer_id = input("\nEnter customer ID: ").strip()

    # Step 2: Select their vehicle
    customer_vehicles = vehicles.get_vehicles_by_customer(customer_id)
    if not customer_vehicles:
        print("This customer has no vehicles on file. Please add a vehicle first.")
        return

    print(f"\n{'ID':<5} {'Vehicle':<30}")
    print("-" * 35)
    for v in customer_vehicles:
        print(f"{v['id']:<5} {v['year']} {v['make']} {v['model']}")

    vehicle_id = input("\nEnter vehicle ID: ").strip()

    # Step 3: Choose service type
    print("\nAvailable service types:")
    for i, service in enumerate(SERVICE_TYPES, 1):
        print(f"  {i}. {service}")

    choice = input("\nSelect service type (number): ").strip()
    try:
        service_type = SERVICE_TYPES[int(choice) - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    # Step 4: Date and time
    date = input("Appointment date (YYYY-MM-DD): ").strip()
    time = input("Appointment time (HH:MM, e.g., 09:30): ").strip()
    notes = input("Notes (optional): ").strip()

    if not date or not time:
        print("Error: Date and time are required.")
        return

    # Save the appointment
    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute(
        """INSERT INTO appointments (vehicle_id, service_type, date, time, notes)
           VALUES (?, ?, ?, ?, ?)""",
        (vehicle_id, service_type, date, time, notes if notes else None)
    )
    connection.commit()
    print(f"\nAppointment booked! (ID: {cursor.lastrowid})")
    print(f"  Service: {service_type}")
    print(f"  Date: {date} at {time}")
    connection.close()


def view_appointments():
    """Display all appointments with vehicle and customer details."""
    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT appointments.id, appointments.service_type, appointments.date,
               appointments.time, appointments.status, appointments.notes,
               vehicles.year, vehicles.make, vehicles.model,
               customers.first_name, customers.last_name
        FROM appointments
        JOIN vehicles ON appointments.vehicle_id = vehicles.id
        JOIN customers ON vehicles.customer_id = customers.id
        ORDER BY appointments.date, appointments.time
    """)
    rows = cursor.fetchall()
    connection.close()

    if not rows:
        print("\nNo appointments found.")
        return

    print(f"\n{'ID':<5} {'Date':<12} {'Time':<8} {'Customer':<20} {'Vehicle':<25} {'Service':<20} {'Status':<12}")
    print("-" * 102)
    for row in rows:
        customer = f"{row['first_name']} {row['last_name']}"
        vehicle = f"{row['year']} {row['make']} {row['model']}"
        print(f"{row['id']:<5} {row['date']:<12} {row['time']:<8} {customer:<20} {vehicle:<25} {row['service_type']:<20} {row['status']:<12}")


def update_appointment_status():
    """Update the status of an existing appointment."""
    print("\n--- Update Appointment Status ---")
    view_appointments()

    appt_id = input("\nEnter appointment ID to update (or 'back' to cancel): ").strip()
    if appt_id.lower() == "back":
        return

    statuses = ["Scheduled", "In Progress", "Completed", "Cancelled"]
    print("\nStatus options:")
    for i, status in enumerate(statuses, 1):
        print(f"  {i}. {status}")

    choice = input("Select new status (number): ").strip()
    try:
        new_status = statuses[int(choice) - 1]
    except (ValueError, IndexError):
        print("Invalid selection.")
        return

    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE appointments SET status = ? WHERE id = ?",
        (new_status, appt_id)
    )
    connection.commit()

    if cursor.rowcount > 0:
        print(f"Appointment #{appt_id} updated to '{new_status}'.")
    else:
        print("Appointment not found.")
    connection.close()


def cancel_appointment():
    """Cancel an appointment by setting its status to Cancelled."""
    print("\n--- Cancel Appointment ---")
    view_appointments()

    appt_id = input("\nEnter appointment ID to cancel (or 'back'): ").strip()
    if appt_id.lower() == "back":
        return

    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute(
        "UPDATE appointments SET status = 'Cancelled' WHERE id = ?",
        (appt_id,)
    )
    connection.commit()

    if cursor.rowcount > 0:
        print(f"Appointment #{appt_id} has been cancelled.")
    else:
        print("Appointment not found.")
    connection.close()
