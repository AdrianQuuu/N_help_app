from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker


DATABASE_URL = "postgresql://fastapi_user:FastAPI123@localhost/fastapi_db" # połączenie z bazą danych 

engine = create_engine(DATABASE_URL) # silnik bazy danych
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) #autocommit - automatyczne zatwierdzanie transakcji, autoflush - automatyczne odświeżanie sesji
Base = declarative_base() #baza klas modeli, czyli klasa bazowa dla wszystkich modeli bazy danych


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
