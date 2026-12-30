from database.model import *
from database import db


def get_booking(session, pnr):
    booking = session.query(Booking).filter_by(pnr=pnr).first()
    if not booking:
        raise ValueError("Booking not found")

    return booking

def seats_free(session, flight_id):
    seats = session.query(Flight).filter_by(flight_id=flight_id).first()
    if not seats:
            raise ValueError("Flight not found")
    return seats

def search_flights_by_id(session, flight_id):
    flight = session.query(Flight).filter_by(flight_id=flight_id).first()
    if not flight:
        raise ValueError("Flight not found")

    return flight

def search_flights_by_origin_and_destination(session, origin, dest):
    flights = session.query(Flight).filter_by(origin=origin, dest=dest).all()
    if not flights:
        raise ValueError("Flight not found")

    return flights

def get_flight_status_by_pnr(session, pnr):
    booking = get_booking(session, pnr)
    flight = search_flights_by_id(session, booking.flight_id)
    return flight.status

def cancel_booking(session, pnr):
    booking = get_booking(session, pnr)
    booking.booking_status = "Cancelled"
    return booking

def affected_bookings(session, flight_id):
    bookings = session.query(Booking).filter_by(flight_id=flight_id).all()
    if not bookings:
        raise ValueError("No bookings found for this flight")

    return bookings

def book_another_flight(session, pnr, new_flight):
    flight = search_flights_by_id(session, new_flight)
    available_seats = flight.seats_free
    if flight and available_seats > 0:
        booking = get_booking(session, pnr)
        if available_seats < booking.passengers:
            raise ValueError("No seats available on this flight")
        booking.flight_id = flight.flight_id
        flight.seats_free -= booking.passengers

    elif flight and available_seats == 0:
        raise ValueError("No seats available on this flight")

    else:
        raise ValueError("Flight not found")
    return flight


# Standalone testing
if __name__ == "__main__":

    with db.session() as session:

        booking = get_booking(session, "P0001")
        print(f"Booking found: Number of passengers - {booking.passengers}, total fare - {booking.fare_per_passenger_inr * booking.passengers}")
        print(f"Booking Status: {booking.booking_status}")
        print()

        seats = seats_free(session, "VT-XYA")
        print(f"Seats available: {seats.seats} for aircraft {seats.aircraft}")
        print()

        flight = search_flights_by_id(session, "XY107")
        print("Below are the flight details:")
        print(f"Flight ID: {flight.flight_id}")
        print(f"Aircraft: {flight.aircraft}")
        print(f"Origin: {flight.origin}")
        print(f"Destination: {flight.dest}")
        print(f"Departure Time: {flight.departs}")
        print(f"Arrival Time: {flight.arrives}")
        print(f"Flight Status: {flight.status}")
        print(f"Seats Free: {flight.seats_free}")
        print()

        flights = search_flights_by_origin_and_destination(session, "DEL", "BOM")
        print("Below are the available flight details: Between DEL and BOM")
        for flight in flights:            
            print(f"Flight ID: {flight.flight_id}")
            print(f"Flight ID: {flight.aircraft}")
            print(f"Origin: {flight.origin}")
            print(f"Destination: {flight.dest}")
            print(f"Departure Time: {flight.departs}")
            print(f"Arrival Time: {flight.arrives}")
            print(f"Flight Status: {flight.status}")
            print(f"Seats Free: {flight.seats_free}")
            print()

        status = get_flight_status_by_pnr(session, "P0001")
        print(f"Flight status for PNR P0001: {status}")
        print()

        #booking = cancel_booking(session, "P0002")
        #print(f"Booking status for PNR P0002: {booking.booking_status}")
        #print()

        booking = get_booking(session, "P0002")
        print(f"Booking found: Number of passengers - {booking.passengers}, total fare - {booking.fare_per_passenger_inr * booking.passengers}")
        print(f"Booking Status: {booking.booking_status}")
        print()

        affected_bookings = affected_bookings(session, "XY112")
        for booking in affected_bookings:
            print(f"Booking found: PNR - {booking.pnr}, Number of passengers - {booking.passengers}, total fare - {booking.fare_per_passenger_inr * booking.passengers}")
            print(f"Booking Status: {booking.booking_status}")
            print()

        flight = book_another_flight(session, "P0001", "XY107")
        print(f"Booking updated for PNR P0001:")
        print("Flight details: ")
        print(f"Flight ID: {flight.flight_id}")
        print(f"Aircraft: {flight.aircraft}")
        print(f"Origin: {flight.origin}")
        print(f"Destination: {flight.dest}")
        print(f"Departure Time: {flight.departs}")
        print(f"Arrival Time: {flight.arrives}")
        print(f"Flight Status: {flight.status}")
        print()