import sqlite3
import random

conn = sqlite3.connect("airline.db")
cursor = conn.cursor()

## Fetch all flight IDs
#cursor.execute("SELECT flight_id FROM flights")
#flights = cursor.fetchall()
#
## Update each flight with random available seats
#for flight in flights:
#    seats = random.randint(20, 50)
#
#    cursor.execute("""
#        UPDATE flights
#        SET seats_free = ?
#        WHERE flight_id = ?
#    """, (seats, flight[0]))
#
#conn.commit()
#
## Verify results
#cursor.execute("""
#    SELECT flight_id, seats_free
#    FROM flights
#""")
#
#for row in cursor.fetchall():
#    print(f"Flight: {row[0]}, Available seats: {row[1]}")
#

## Add new flight_id, and booking_status column
#cursor.execute("""
#    ALTER TABLE bookings
#    ADD COLUMN flight_id TEXT
#""")
#
## List of flight IDs
#flight_ids = [f"XY{i}" for i in range(101, 141)]
#
## Fetch all booking PNRs
#cursor.execute("SELECT pnr FROM bookings")
#bookings = cursor.fetchall()
#
## Assign random flight IDs to each booking
#for booking in bookings:
#    flight_id = random.choice(flight_ids)
#
#    cursor.execute("""
#        UPDATE bookings
#        SET flight_id = ?
#        WHERE pnr = ?
#    """, (flight_id, booking[0]))
#
#conn.commit()
#
## Verify results
#cursor.execute("""
#    SELECT pnr, flight_id
#    FROM bookings
#""")
#
#for row in cursor.fetchall():
#    print(f"PNR: {row[0]}, Flight ID: {row[1]}")
#
#
# Add booking_status column
cursor.execute("""
    ALTER TABLE bookings
    ADD COLUMN booking_status TEXT
""")

# Update all rows with Booked status
cursor.execute("""
    UPDATE bookings
    SET booking_status = 'Booked'
""")

conn.commit()

# Verify results
cursor.execute("""
    SELECT pnr, booking_status
    FROM bookings
""")

for row in cursor.fetchall():
    print(f"PNR: {row[0]}, Booking Status: {row[1]}")



conn.close()