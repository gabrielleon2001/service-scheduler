"""
Customer management module.
Functions to add, view, search, and delete customers.
"""

import database


def add_customer():
    """Add a new customer to the database."""
    print("\n--- Add New Customer ---")
    first_name = input("First name: ").strip()
    last_name = input("Last name: ").strip()
    phone = input("Phone number: ").strip()
    email = input("Email (optional, press Enter to skip): ").strip()

    if not first_name or not last_name or not phone:
        print("Error: First name, last name, and phone are required.")
        return

    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO customers (first_name, last_name, phone, email) VALUES (?, ?, ?, ?)",
        (first_name, last_name, phone, email if email else None)
    )
    connection.commit()
    print(f"Customer '{first_name} {last_name}' added successfully! (ID: {cursor.lastrowid})")
    connection.close()


def view_all_customers():
    """Display all customers in the database."""
    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM customers ORDER BY last_name, first_name")
    rows = cursor.fetchall()
    connection.close()

    if not rows:
        print("\nNo customers found.")
        return

    print(f"\n{'ID':<5} {'Name':<25} {'Phone':<15} {'Email':<25}")
    print("-" * 70)
    for row in rows:
        name = f"{row['first_name']} {row['last_name']}"
        email = row['email'] if row['email'] else "N/A"
        print(f"{row['id']:<5} {name:<25} {row['phone']:<15} {email:<25}")


def search_customer(search_term):
    """Search for customers by name or phone number. Returns list of matches."""
    connection = database.connect()
    cursor = connection.cursor()
    cursor.execute(
        """SELECT * FROM customers
           WHERE first_name LIKE ? OR last_name LIKE ? OR phone LIKE ?""",
        (f"%{search_term}%", f"%{search_term}%", f"%{search_term}%")
    )
    rows = cursor.fetchall()
    connection.close()
    return rows


def delete_customer():
    """Delete a customer by their ID."""
    print("\n--- Delete Customer ---")
    view_all_customers()
    customer_id = input("\nEnter customer ID to delete (or 'back' to cancel): ").strip()

    if customer_id.lower() == "back":
        return

    connection = database.connect()
    cursor = connection.cursor()

    # Check if customer exists
    cursor.execute("SELECT * FROM customers WHERE id = ?", (customer_id,))
    customer = cursor.fetchone()

    if not customer:
        print("Customer not found.")
        connection.close()
        return

    # Delete related appointments and vehicles first
    cursor.execute("""
        DELETE FROM appointments WHERE vehicle_id IN
        (SELECT id FROM vehicles WHERE customer_id = ?)
    """, (customer_id,))
    cursor.execute("DELETE FROM vehicles WHERE customer_id = ?", (customer_id,))
    cursor.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
    connection.commit()
    print(f"Customer '{customer['first_name']} {customer['last_name']}' and their records deleted.")
    connection.close()
