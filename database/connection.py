from contextlib import contextmanager
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker
from database.model import Base


class Database:
    def __init__(self, db_url, echo=False):
        self.engine = create_engine(
            db_url, 
            echo=echo)
        if self.engine.dialect.name == "sqlite":
            event.listen(self.engine, "connect", self._turn_on_foreign_keys)
        self._new_session  = sessionmaker(bind=self.engine)


    @staticmethod
    def _turn_on_foreign_keys(db_conn, record):
        db_conn.execute("PRAGMA foreign_keys=ON")

    def create_tables(self):
        Base.metadata.create_all(self.engine)

    @contextmanager
    def session(self):
        """Commits at the end, rolls back on any error, always closes."""
        with self._new_session.begin() as s:
            yield s

    def close(self):
        self.engine.dispose()