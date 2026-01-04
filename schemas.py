from pydantic import BaseModel, EmailStr

#do tworzenia użytkownika

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

#do odpowiedzi z danymi użytkownika
class UserRead(BaseModel):
    id: int
    name: str
    email: EmailStr

    class Config:
        from_attributes = True # pydantic v2, pozwala czytać dane z modeli sqlalchemy


