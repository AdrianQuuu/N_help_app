from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, Base, engine
from models import User, UserCreate, UserResponse, Request, RequestCreate, RequestResponse
from passlib.context import CryptContext

#biblioteka do funkcji
from math import radians, cos, sin, asin, sqrt

#biblioteka do mapy
from datetime import datetime, timedelta, timezone #czas i odstępy czasu
from jose import JWTError, jwt # JSON Web Token, biblioteka do tworzenia tokenów
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm #biblioteka do uwierzytelniania, OAuth2


#kongifuracja OATH2
SECRET_KEY = "testy1234" #klucz do tworzenia tokenów
ALGORITHM = "HS256" #algorytm do tworzenia tokenów
ACCESS_TOKEN_EXPIRE_MINUTES = 60    #czas ważności tokenu w minutach



# Tworzenie tabel w bazie danych
Base.metadata.create_all(bind=engine)


# Inicjalizacja aplikacji FastAPI
app = FastAPI(title = "Neiberhood Help API", version = "1.0.0")

# Konfiguracja OAuth2
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Nieprawidłowe dane uwierzytelniające",
        headers={"WWW-Authenticate": "Bearer"},      
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_expception
        return User
    except JWTError:    
        raise credentials_exception
    



#funncka pomocnicza - uwieżytelnianie użytkownika

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def authenticate_user(db, email: str, password: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

#tworzenie tokenu dostępu

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + (expires_delta or timedelta(minutes = ACCESS_TOKEN_EXPIRE_MINUTES))
        to_encode.update({"exp": expire})
        encode_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
        return encode_jwt
    



    

        
# Endpoint do logowania i uzyskiwania tokenu dostępu

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Nieprawidłowe dane uwierzytelniające", headers={"WWW-Authenticate": "Bearer"})
    acces_token = create_access_token(data={"sub":user.email})
    return{"acces_token": acces_token, "token_type": "bearer"}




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

   
   
   
    #hashowanie haseł
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

@app.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return db.query(User).all()

# Endpoint do tworzenia zgłoszenia
@app.post("/requests/", response_model=RequestResponse)
def create_request(request: RequestCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)): #dodanie zależności current_user, który reprezentuje zalogowanego użytkownika
    db_request = Request(**request.model_dump(), user_id=current_user.id)
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

# Endpoint do pobierania wszystkich zgłoszeń
@app.get("/requests/", response_model=list[RequestResponse])
def get_requests(db: Session = Depends(get_db)):
    return db.query(Request).all()
  


# funckja do obliczania odgległości

def haversine(lat1, lon1, lat2, lon2):
    R = 6371 
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    c = 2 * asin(sqrt(a))
    return R * c

# Endpoint do pobierania zgłoszeń w określonym promieniu od użytkownika
@app.get("/requests/nearby/", response_model=list[RequestResponse])
def get_nearby_requests(user_lat: float, user_lon: float, radius_km: float, db: Session = Depends(get_db)):
    request = db.query(Request).all()
    nearby = []
    for req in request:
        distance = haversine(user_lat, user_lon, req.latitude, req.longitude)
        if distance <= radius_km:
            nearby.append(req)
    return nearby









