from datetime import datetime
from sqlalchemy import ForeignKey, create_engine, event
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, sessionmaker

engine = create_engine("sqlite:///airline.db")
Session = sessionmaker(engine)

@event.listens_for(engine, "connect")
def turn_on_foreign_keys(connection, record):  # SQLite only
    connection.execute("PRAGMA foreign_keys=ON")

class Base(DeclarativeBase):
    pass

class Aircraft(Base):
    __tablename__ = "aircraft"
    aircraft: Mapped[str] = mapped_column(primary_key=True)
    type: Mapped[str]
    seats: Mapped[int]
    start_airport: Mapped[str]
    role: Mapped[str]

class Crew(Base):
    __tablename__ = "crews"
    crew: Mapped[str] = mapped_column(primary_key=True)
    type_rating: Mapped[str]
    base: Mapped[str]
    role: Mapped[str]
    report_or_available_from: Mapped[datetime]

class Flight(Base):
    __tablename__ = "flights"
    flight_id: Mapped[str] = mapped_column(primary_key=True)
    round_trip: Mapped[str]
    origin: Mapped[str]
    dest: Mapped[str]
    departs: Mapped[datetime]
    arrives: Mapped[datetime]
    block_min: Mapped[int]
    aircraft: Mapped[str] = mapped_column(ForeignKey("aircraft.aircraft"))
    crew: Mapped[str] = mapped_column(ForeignKey("crews.crew"))
    status: Mapped[str] = mapped_column(default="scheduled")  # not in the CSV

class Booking(Base):
    __tablename__ = "bookings"
    pnr: Mapped[str] = mapped_column(primary_key=True)
    passengers: Mapped[int]
    fare_per_passenger_inr: Mapped[int]
    category: Mapped[str]
    legs: Mapped[list["BookingFlight"]] = relationship(
        order_by="BookingFlight.leg", cascade="all, delete-orphan")

class BookingFlight(Base):  # one row per flight in a booking
    __tablename__ = "booking_flights"
    pnr: Mapped[str] = mapped_column(ForeignKey("bookings.pnr"), primary_key=True)
    leg: Mapped[int] = mapped_column(primary_key=True)  # 1 = first flight
    flight_id: Mapped[str] = mapped_column(ForeignKey("flights.flight_id"))