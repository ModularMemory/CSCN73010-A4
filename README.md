# Movie Ticket Booking System

A small python movie booking library for CSCN73010 Assignment 4.


## Business Rules

1. Customers must be at least 13 years old to book tickets.
2. Ticket quantity must be greater than zero.
3. Customers cannot book more tickets than available seats.
4. Successful bookings reduce the available seat count.
5. Sold-out movies cannot accept additional bookings.


## Running the Tests

1. python -m venv .venv
2. ./.venv/Scripts/Activate.ps1
3. pip install -r requirements.txt
4. python -m pytest


## Packaging

1. python -m venv .venv
2. ./.venv/Scripts/Activate.ps1
3. pip install -r requirements.txt
4. python -m build
5. python -m twine check --strict dist/*