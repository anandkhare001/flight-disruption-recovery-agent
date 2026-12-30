import os
from database.connection import Database

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///airline.db")

db = Database(DATABASE_URL, echo=False)