"""
Database module for the Auto Service Scheduler.
Handles creating tables and connecting to SQLite.
"""

import sqlite3

DB_NAME = "service_scheduler.db"


def connect():
    """Create and return a connection to the database."""
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row  # allows accessing columns by name
    return connection


def create_tables():
    """Create the customers, vehicles, and appointments tables if they don't exist."""
    connection = connect()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER NOT NULL,
            make TEXT NOT NULL,
            model TEXT NOT NULL,
            year INTEGER NOT NULL,
            vin TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers (id)
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_id INTEGER NOT NULL,
            service_type TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT DEFAULT 'Scheduled',
            notes TEXT,
            FOREIGN KEY (vehicle_id) REFERENCES vehicles (id)
        )
    """)

    connection.commit()
    connection.close()
    print("Database tables are ready.")
