from datetime import datetime
from sqlalchemy import select, update
from model import Base, Booking, Flight, Session, engine

# CREATE
def add_flight(s, **data):
    flight = Flight(**data)
    s.add(flight)
    return flight

def add_booking(s, **data):
    booking = Booking(**data)
    s.add(booking)
    return booking

# READ
def get_booking(s, pnr):
    return s.get(Booking, pnr)

def search_flights(s, origin, dest, seats):
    query = (select(Flight)
             .where(Flight.origin == origin, Flight.dest == dest,
                    Flight.status == "scheduled", Flight.seats_free >= seats)
             .order_by(Flight.departs))
    return s.scalars(query).all()

# UPDATE
def rebook(s, pnr, new_flight_id):
    booking = s.get(Booking, pnr)
    if booking is None:
        raise ValueError("Booking not found")
    if booking.flight_id == new_flight_id:
        raise ValueError("Already on this flight")
    result = s.execute(
        update(Flight)
        .where(Flight.flight_id == new_flight_id,
               Flight.status == "scheduled",
               Flight.seats_free >= booking.passengers)
        .values(seats_free=Flight.seats_free - booking.passengers))
    if result.rowcount == 0:
        raise ValueError("Flight unavailable or not enough seats")
    booking.flight_id = new_flight_id
    return booking

# DELETE
def delete_booking(s, pnr):
    booking = s.get(Booking, pnr)
    if booking is None:
        raise ValueError("Booking not found")
    s.delete(booking)

if __name__ == "__main__":
    Base.metadata.drop_all(engine)  # practice only: wipes the tables
    Base.metadata.create_all(engine)

    with Session.begin() as s:
        add_flight(s, flight_id="XY203", origin="DEL", dest="BOM", seats_free=0,
                   departs=datetime(2027, 1, 15, 9), status="cancelled")
        add_flight(s, flight_id="XY207", origin="DEL", dest="BOM", seats_free=5,
                   departs=datetime(2027, 1, 15, 14))
        s.flush()  # save flights before the booking that needs them
        add_booking(s, pnr="PNR001", name="Asha", passengers=2, flight_id="XY203")

    with Session.begin() as s:
        print([f.flight_id for f in search_flights(s, "DEL", "BOM", 2)])
        rebook(s, "PNR001", "XY207")

    with Session.begin() as s:
        booking = get_booking(s, "PNR001")
        print(booking.name, booking.flight_id, booking.flight.seats_free)
        delete_booking(s, "PNR001")

    with Session() as s:
        print(get_booking(s, "PNR001"))