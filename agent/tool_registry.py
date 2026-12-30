from agent.tools import *

STATUS_TOOLS = [
    get_booking,
    get_flight_status,
    affected_booking
]

REBOOKING_TOOLS = [
    get_booking,
    search_flights_by_origin_and_destination,
    book_another_flight,
]

CANCELLATION_TOOLS = [
    get_booking,
    cancel_booking,
]