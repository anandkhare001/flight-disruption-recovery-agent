from contextlib import contextmanager
from database import db


@contextmanager
def get_session():
    with db.session() as session:
        yield session
    # The session will be automatically closed after the context manager exits

    