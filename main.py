from fastapi import FastAPI
from sqlalchemy import Column, Integer, String, Float, ForeignKey #importowanie foreign key czyli klucza obcego
from sqlalchemy.orm import relationship, Session
from database import Base, engine, get_db
from pydantic import BaseModel
from passlib.context import CryptContext #biblioteka do hashowania haseł



#konfiguracja haseł

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto") #bcrypt - algorytm hashowania haseł #ustawienie kontekstu hashowania haseł


#modele sqlalchemy 

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    latitude = Column(Float, nullable=True)  #dodatkowa kolumna na szerokość geograficzną
    longitude = Column(Float, nullable=True)  #dodatkowa kolumna na długość geograficzną


class Request(Base):
    __tablename__ = "requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id")) #klucz obcy do tabeli users
    title = Column(String)
    description = Column(String)
    latitude = Column(Float)  #szerokość geograficzna zgłoszenia
    longitude = Column(Float)  #długość geograficzna zgłoszenia

    user = relationship("User")  #relacja z modelem User, czyli powiązanie zgłoszenia z użytkownikiem

#tworzenie tabel w bazie danych
Base.metadata.create_all(bind=engine)


#modele pydantic

class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True #umożliwia konwersję z modeli SQLAlchemy na modele Pydantic, czyli zwracanie danych w odpowiedzi API


class RequestCreate(BaseModel):
    title: str
    description: str
    latitude: float
    longitude: float
    radius_km: float  #promień wyszukiwania w kilometrach

class RequestResponse(BaseModel):
    id: int
    user_id: int

    class Config:
        orm_mode = True #umożliwia konwersję z modeli SQLAlchemy na modele Pydantic, czyli zwracanie danych w odpowiedzi API

app = FastAPI() #tworzenie instancji aplikacji FastAPI

