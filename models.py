from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from database import Base


# Model bazy danych dla użytkownika
class User(Base):
    __tablename__ = "users" #nazwa tabeli w bazie danych
    id = Column(Integer, primary_key=True, index=True) #id użytkownika
    name = Column(String, index=True) #nazwa użytkownika
    email = Column(String, unique=True, index=True) #email użytkownika
    hashed_password = Column(String) #zahashowane hasło użytkownika
    latitude = Column(Float, nullable=True) #szerokość geograficzna użytkownika
    longitude = Column(Float, nullable=True) #długość geograficzna użytkownika



class Request(Base):
    __tablename__ = "requests" #nazwa tabeli w bazie danych
    id = Column(Integer, primary_key=True, index=True) #id zgłoszenia
    user_id = Column(Integer, ForeignKey("users.id")) #id użytkownika zgłaszającego
    title = Column(String, index=True, nullable=False) #tytuł zgłoszenia
    description = Column(String, index=True, nullable=False) #opis zgłoszenia
    latitude = Column(Float, nullable=False) #szerokość geograficzna zgłoszenia
    longitude = Column(Float, nullable=False) #długość geograficzna zgłoszenia
    radius_km = Column(Float, nullable=False) #promień zgłoszenia w km

    user = relationship("User") #relacja z modelem użytkownika


#modele pydantic dla użytkownika
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True

class RequestCreate(BaseModel):
    title: str
    description: str
    latitude: float
    longitude: float
    radius_km: float

class RequestResponse(BaseModel):
    id: int
    user_id: int

    class Config:
        orm_mode = True

