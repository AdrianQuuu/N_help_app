from pydantic import BaseModel

#do tworzenia użytkownika

class UserCreate(BaseModel):
    name: str
    email: str
    password: str

#do odpowiedzi z danymi użytkownika
class UserRead(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True # pydantic v2, pozwala czytać dane z modeli sqlalchemy


