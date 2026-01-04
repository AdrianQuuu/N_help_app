from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from models import User, UserCreate, UserResponse, Request, RequestCreate, RequestResponse
from passlib.context import CryptContext

#hashowanie haseł
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# Tworzenie tabel w bazie danych
Base.metadata.create_all(bind=engine)


# Inicjalizacja aplikacji FastAPI
app = FastAPI(title = "Neiberhood Help API", version = "1.0.0")


# Endpoint do rejestracji użytkownika
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email został już użyty")
    hashed_password = pwd_context.hash(user.password)
    db_user = User(name=user.name, email=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return db.query(User).all()

# Endpoint do tworzenia zgłoszenia
@app.post("/requests/", response_model=RequestResponse)
def create_request(request: RequestCreate, user_id: int=1, db: Session = Depends(get_db)): #user_id tymczasowo na sztywno ustawione na 1
    db_request = Request(**request.model_dump(), user_id=user_id)
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

# Endpoint do pobierania wszystkich zgłoszeń
@app.get("/requests/", response_model=list[RequestResponse])
def get_requests(db: Session = Depends(get_db)):
    return db.query(Request).all()
  
    