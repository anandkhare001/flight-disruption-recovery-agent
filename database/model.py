
from datetime import datetime

from sqlalchemy import (
    CheckConstraint,
    ForeignKey
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship
)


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

    __table_args__ = (
        CheckConstraint("seats_free >= 0"),
    )

    flight_id: Mapped[str] = mapped_column(primary_key=True)
    round_trip: Mapped[str]
    origin: Mapped[str]
    dest: Mapped[str]
    departs: Mapped[datetime]
    arrives: Mapped[datetime]
    block_min: Mapped[int]
    seats_free: Mapped[int]

    aircraft: Mapped[str] = mapped_column(
        ForeignKey("aircraft.aircraft")
    )

    crew: Mapped[str] = mapped_column(
        ForeignKey("crews.crew")
    )

    status: Mapped[str] = mapped_column(default="scheduled")

    # One flight can have multiple booking-flight records
    bookings: Mapped[list["BookingFlight"]] = relationship(
        back_populates="flight"
    )


class Booking(Base):
    __tablename__ = "bookings"

    pnr: Mapped[str] = mapped_column(primary_key=True)
    passengers: Mapped[int]
    fare_per_passenger_inr: Mapped[int]
    category: Mapped[str]
    flight_id: Mapped[str]
    booking_status: Mapped[str] = mapped_column(default="Booked")

    # One booking can contain multiple flight legs
    legs: Mapped[list["BookingFlight"]] = relationship(
        back_populates="booking",
        order_by="BookingFlight.leg",
        cascade="all, delete-orphan"
    )


class BookingFlight(Base):
    __tablename__ = "booking_flights"

    pnr: Mapped[str] = mapped_column(
        ForeignKey("bookings.pnr"),
        primary_key=True
    )

    leg: Mapped[int] = mapped_column(primary_key=True)

    flight_id: Mapped[str] = mapped_column(
        ForeignKey("flights.flight_id")
    )

    booking: Mapped["Booking"] = relationship(
        back_populates="legs"
    )

    flight: Mapped["Flight"] = relationship(
        back_populates="bookings"
    )
