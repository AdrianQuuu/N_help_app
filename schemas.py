from pydantic import BaseModel

# -------------------
# DO TWORZENIA UŻYTKOWNIKA
# -------------------
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

# -------------------
# DO ODPOWIEDZI API (bez hasła)
# -------------------
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True  # Pydantic v2

# -------------------
# DO ODCZYTU UŻYTKOWNIKA (GET)
# -------------------
class UserRead(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True  # Pydantic v2