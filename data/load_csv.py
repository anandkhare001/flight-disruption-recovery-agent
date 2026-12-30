import csv
from datetime import datetime
from pathlib import Path
from sqlalchemy import func, insert, select
from csv_model import Aircraft, Base, Booking, BookingFlight, Crew, Flight, Session, engine

DATA = Path(__file__).parent / ""

def read_csv(model):
    """Read <table name>.csv and convert text to the column types."""
    rows = []
    with open(DATA / f"{model.__tablename__}.csv", newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            for name, value in row.items():
                column = model.__table__.columns.get(name)
                if column is None:
                    continue  # bookings.csv has "flights", handled below
                if column.type.python_type is int:
                    row[name] = int(value)
                elif column.type.python_type is datetime:
                    row[name] = datetime.strptime(value, "%Y-%m-%d %H:%M")
            rows.append(row)
    return rows

def load_all():
    Base.metadata.drop_all(engine)  # wipes old data, so it is safe to rerun
    Base.metadata.create_all(engine)

    bookings = read_csv(Booking)
    legs = []
    for booking in bookings:
        for number, flight_id in enumerate(booking.pop("flights").split("|"), start=1):
            legs.append({"pnr": booking["pnr"], "leg": number, "flight_id": flight_id})

    with Session.begin() as s:  # parents first, then the tables that point to them
        s.execute(insert(Aircraft), read_csv(Aircraft))
        s.execute(insert(Crew), read_csv(Crew))
        s.execute(insert(Flight), read_csv(Flight))
        s.execute(insert(Booking), bookings)
        s.execute(insert(BookingFlight), legs)

if __name__ == "__main__":
    load_all()
    with Session() as s:
        for model in (Aircraft, Crew, Flight, Booking, BookingFlight):
            print(model.__tablename__, s.scalar(select(func.count()).select_from(model)))