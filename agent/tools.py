from dataclasses import dataclass
from langchain.agents import tool, ToolRunTime
from database.dependancy import get_session
from database.repository import *


@dataclass
class Ctx:
    pnr: str
    flight_id: str
    origin: str
    destination: str


@tool
def get_booking(ctx: Ctx) -> str:
    with get_session() as session:
        from dataclasses import dataclass
from langchain.agents import tool, ToolRunTime
from database import db, repository


@dataclass
class Ctx:
    pnr: str
    flight_id: str
    origin: str
    destination: str


@tool
def get_booking(ctx: Ctx) -> str:
    with db.session() as session:
        booking = repository.get_booking(session, ctx.pnr)
        return f"Booking found: Number of passengers - {booking.passengers}, " \
               f"total fare - {booking.fare_per_passenger_inr * booking.passengers}, " \
               f"Booking Status: {booking.booking_status}"

@tool
def get_flight_status(ctx: Ctx):
    with get_session() as session:
        flight = get_flight_status_by_pnr(session, ctx.pnr)
        return f"Flight Status: {flight.status}"

@tool
def search_flights_by_origin_and_destination(ctx: Ctx):
    with get_session() as session:
        flights = search_flights_by_origin_and_destination(session, ctx.origin, ctx.destination)
        for flight in flights:
            print(f"Flight ID: {flight.id}, Origin: {flight.origin}, \
                  Destination: {flight.destination}, Status: {flight.status}")
        return flights

@tool
def affected_booking(ctx: Ctx):
    with get_session() as session:
        bookings = affected_bookings(session, ctx.flight_id)
        result = []
        for booking in bookings:
            result.append(f"Booking found: PNR - {booking.pnr}, Number of passengers - {booking.passengers}, " \
                          f"total fare - {booking.fare_per_passenger_inr * booking.passengers}, " \
                          f"Booking Status: {booking.booking_status}")
        return "\n".join(result)
    
@tool
def cancel_booking(ctx: Ctx):
    with get_session() as session:
        booking = cancel_booking(session, ctx.pnr)
        return f"Booking cancelled: PNR - {booking.pnr}, \
            Booking Status: {booking.booking_status}"

@tool 
def book_another_flight(ctx: Ctx):
    with get_session() as session:
        flight = book_another_flight(session, ctx.pnr, ctx.flight_id)
        return f"Booking updated for PNR {ctx.pnr}: Flight ID - {flight.flight_id}, " \
               f"Aircraft - {flight.aircraft}, Origin - {flight.origin}, Destination - {flight.dest}, " \
               f"Departure Time - {flight.departs}, Arrival Time - {flight.arrives}, " \
               f"Flight Status - {flight.status}"