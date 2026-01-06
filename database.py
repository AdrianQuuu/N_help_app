from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# ---- Konfiguracja bazy danych ----
DATABASE_URL = "postgresql://fastapi_user:FastAPI123@localhost/fastabi_db"  # adres bazy w PostgreSQL

# Tworzenie silnika bazy danych
engine = create_engine(DATABASE_URL)

# Konfiguracja sesji
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Bazowa klasa dla modeli
Base = declarative_base()

# Funkcja zwracająca sesję bazy danych
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()