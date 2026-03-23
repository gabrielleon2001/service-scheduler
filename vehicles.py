"""
Vehicle management module.
Functions to add and view vehicles linked to customers.
"""

import database
import customers


def add_vehicle():
    """Add a new vehicle for an existing customer."""
    print("\n--- Add New Vehicle ---")
    search = input("Search customer by name or phone: ").strip()

    if not search:
        print("Please enter a search term.")
        return

    results = customers.search_customer(search)

    if not results:
        print("No customers found. Please add the customer first.")
        return

    # Show matching customers
    print(f"\n{'ID':<5} {'Name':<25} {'Phone':<15}")
    print("-" * 45)
    for row in results:
        name = f"{row['first_name']} {row['last_name']}"
        print(f"{row['id']:<5} {name:<25} {row['phone']:<15}")

    customer_id = input("\nEnter customer ID: ").strip()

    make = input("Vehicle make (e.g., Chevrolet): ").strip()
    model = input("Vehicle model (e.g., Malibu): ").strip()
    year = input("Vehicle year: ").strip()
    vin = input("VIN (optional, press Enter to skip): ").strip()

    if not make or not model or not year:
        print("Error: Make, model, and year are required.")
        return

    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO vehicles (customer_id, make, model, year, vin) VALUES (?, ?, ?, ?, ?)",
        (customer_id, make, model, int(year), vin if vin else None)
    )
    connection.commit()
    print(f"Vehicle '{year} {make} {model}' added successfully! (ID: {cursor.lastrowid})")
    connection.close()


def view_all_vehicles():
    """Display all vehicles with their owner information."""
    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT vehicles.id, vehicles.make, vehicles.model, vehicles.year, vehicles.vin,
               customers.first_name, customers.last_name
        FROM vehicles
        JOIN customers ON vehicles.customer_id = customers.id
        ORDER BY customers.last_name
    """)
    rows = cursor.fetchall()
    connection.close()

    if not rows:
        print("\nNo vehicles found.")
        return

    print(f"\n{'ID':<5} {'Vehicle':<30} {'Owner':<25} {'VIN':<20}")
    print("-" * 80)
    for row in rows:
        vehicle = f"{row['year']} {row['make']} {row['model']}"
        owner = f"{row['first_name']} {row['last_name']}"
        vin = row['vin'] if row['vin'] else "N/A"
        print(f"{row['id']:<5} {vehicle:<30} {owner:<25} {vin:<20}")


def get_vehicles_by_customer(customer_id):
    """Get all vehicles for a specific customer."""
    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM vehicles WHERE customer_id = ?", (customer_id,))
    rows = cursor.fetchall()
    connection.close()
    return rows
