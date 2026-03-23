"""
Auto Service Scheduler - Main Application
A command-line tool for managing auto service appointments.
Built by Gabriel Leon.
"""

import database
import customers
import vehicles
import appointments


def show_main_menu():
    """Display the main menu options."""
    print("\n" + "=" * 50)
    print("       AUTO SERVICE SCHEDULER")
    print("=" * 50)
    print("  1. Customer Management")
    print("  2. Vehicle Management")
    print("  3. Appointment Management")
    print("  4. Quick View - Today's Schedule")
    print("  0. Exit")
    print("=" * 50)


def show_customer_menu():
    """Display customer management options."""
    print("\n--- Customer Management ---")
    print("  1. Add New Customer")
    print("  2. View All Customers")
    print("  3. Search Customers")
    print("  4. Delete Customer")
    print("  0. Back to Main Menu")


def show_vehicle_menu():
    """Display vehicle management options."""
    print("\n--- Vehicle Management ---")
    print("  1. Add New Vehicle")
    print("  2. View All Vehicles")
    print("  0. Back to Main Menu")


def show_appointment_menu():
    """Display appointment management options."""
    print("\n--- Appointment Management ---")
    print("  1. Book New Appointment")
    print("  2. View All Appointments")
    print("  3. Update Appointment Status")
    print("  4. Cancel Appointment")
    print("  0. Back to Main Menu")


def handle_customer_menu():
    """Handle customer management choices."""
    while True:
        show_customer_menu()
        choice = input("\nSelect option: ").strip()

        if choice == "1":
            customers.add_customer()
        elif choice == "2":
            customers.view_all_customers()
        elif choice == "3":
            search = input("Search by name or phone: ").strip()
            results = customers.search_customer(search)
            if results:
                print(f"\n{'ID':<5} {'Name':<25} {'Phone':<15}")
                print("-" * 45)
                for row in results:
                    name = f"{row['first_name']} {row['last_name']}"
                    print(f"{row['id']:<5} {name:<25} {row['phone']:<15}")
            else:
                print("No customers found.")
        elif choice == "4":
            customers.delete_customer()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


def handle_vehicle_menu():
    """Handle vehicle management choices."""
    while True:
        show_vehicle_menu()
        choice = input("\nSelect option: ").strip()

        if choice == "1":
            vehicles.add_vehicle()
        elif choice == "2":
            vehicles.view_all_vehicles()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


def handle_appointment_menu():
    """Handle appointment management choices."""
    while True:
        show_appointment_menu()
        choice = input("\nSelect option: ").strip()

        if choice == "1":
            appointments.book_appointment()
        elif choice == "2":
            appointments.view_appointments()
        elif choice == "3":
            appointments.update_appointment_status()
        elif choice == "4":
            appointments.cancel_appointment()
        elif choice == "0":
            break
        else:
            print("Invalid option. Please try again.")


def view_today_schedule():
    """Show today's appointments as a quick view."""
    from datetime import date
    today = date.today().strftime("%Y-%m-%d")

    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT appointments.time, appointments.service_type, appointments.status,
               vehicles.year, vehicles.make, vehicles.model,
               customers.first_name, customers.last_name
        FROM appointments
        JOIN vehicles ON appointments.vehicle_id = vehicles.id
        JOIN customers ON vehicles.customer_id = customers.id
        WHERE appointments.date = ?
        ORDER BY appointments.time
    """, (today,))
    rows = cursor.fetchall()
    connection.close()

    print(f"\n--- Today's Schedule ({today}) ---")
    if not rows:
        print("No appointments scheduled for today.")
        return

    print(f"{'Time':<8} {'Customer':<20} {'Vehicle':<25} {'Service':<20} {'Status':<12}")
    print("-" * 85)
    for row in rows:
        customer = f"{row['first_name']} {row['last_name']}"
        vehicle = f"{row['year']} {row['make']} {row['model']}"
        print(f"{row['time']:<8} {customer:<20} {vehicle:<25} {row['service_type']:<20} {row['status']:<12}")


def main():
    """Run the main application loop."""
    # Set up the database when the app starts
    database.create_tables()

    print("\nWelcome to the Auto Service Scheduler!")

    while True:
        show_main_menu()
        choice = input("\nSelect option: ").strip()

        if choice == "1":
            handle_customer_menu()
        elif choice == "2":
            handle_vehicle_menu()
        elif choice == "3":
            handle_appointment_menu()
        elif choice == "4":
            view_today_schedule()
        elif choice == "0":
            print("\nThank you for using Auto Service Scheduler. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
