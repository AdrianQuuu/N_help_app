from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from pydantic import BaseModel, Field
from database import Base

# -------------------
# MODELE SQLALCHEMY
# -------------------

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)


class Request(Base):
    __tablename__ = "requests"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    title = Column(String, index=True, nullable=False)
    description = Column(String, index=True, nullable=False)
    latitude = Column(Float, nullable=False)
    longitude = Column(Float, nullable=False)
    radius_km = Column(Float, nullable=False)
    
    user = relationship("User")


# -------------------
# MODELE Pydantic
# -------------------

# Użytkownik do tworzenia
class UserCreate(BaseModel):
    name: str
    email: str
    password: str = Field(..., max_length=72)

# Użytkownik do zwracania w API (bez hasła)
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True  # Pydantic v2


# Zgłoszenie do tworzenia
class RequestCreate(BaseModel):
    title: str
    description: str
    latitude: float
    longitude: float
    radius_km: float

# Zgłoszenie do zwracania w API
class RequestResponse(BaseModel):
    id: int
    user_id: int
    title: str
    description: str
    latitude: float
    longitude: float
    radius_km: float

    class Config:
        from_attributes = True  # Pydantic v2