from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DB_DRIVER = "postgresql"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "hostel_management"
DB_USER = "postgres"
DB_PASSWORD = "anyhowatm%40123"

DATABASE_URL = f"{DB_DRIVER}://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()