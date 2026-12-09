from sqlalchemy.orm import DeclarativeBase
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

Database_URL = "postgresql+psycopg://postgres:2001@localhost:5432/finance tracker"
engine = create_engine(Database_URL)

session_local = sessionmaker(bind=engine, autoflush=False, autocommit=False)

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()


class Base(DeclarativeBase):
    pass