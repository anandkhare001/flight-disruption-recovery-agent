from database.model import *
from database import db
import time

flight_ids = ["XY106"] #, "XY110", "XY115", "XY120", "XY130", "XY140"]

with db.session() as session:

    for flight_id in flight_ids:

        flight = session.query(Flight).filter_by(
            flight_id=flight_id
        ).first()

        if flight:
            flight.status = "Cancelled"
            print(f"{flight_id} cancelled")
        else:
            print(f"{flight_id} not found")

        time.sleep(5)