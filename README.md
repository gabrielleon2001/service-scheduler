# Auto Service Scheduler

A command-line application for managing auto service appointments, built with Python and SQLite.

Inspired by real-world workflows from my experience as a Service Advisor at a car dealership.

## Features

- **Customer Management** — Add, search, view, and delete customers
- **Vehicle Tracking** — Register vehicles linked to customer profiles
- **Appointment Booking** — Schedule service appointments with date, time, and service type
- **Status Updates** — Track appointments through Scheduled, In Progress, Completed, and Cancelled
- **Today's Schedule** — Quick view of all appointments for the current day

## How to Run

```bash
# Clone the repository
git clone https://github.com/gabrielleon2001/service-scheduler.git
cd service-scheduler

# Run the application
python main.py
```

No extra libraries needed — this project uses only Python's built-in `sqlite3` module.

## Project Structure

```
service-scheduler/
├── main.py            # Main app with menus and navigation
├── database.py        # Database connection and table setup
├── customers.py       # Customer management functions
├── vehicles.py        # Vehicle management functions
├── appointments.py    # Appointment booking and tracking
├── .gitignore         # Ignores database and cache files
└── README.md
```

## What I Learned

- Working with SQLite databases in Python
- Organizing code across multiple modules
- Building interactive command-line interfaces
- Writing SQL queries with JOINs and foreign keys
- Connecting real-world work experience to software solutions

## Author

Gabriel Leon — [GitHub](https://github.com/gabrielleon2001)
