from pydantic import BaseModel, Field, ConfigDict


class UserCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    email: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=3, max_length=50)

class UserUpdate(BaseModel):
    name: str | None = Field(min_length=3, max_length=50)
    email: str | None = Field(min_length=3, max_length=50)
    password: str | None = Field(min_length=3, max_length=50)

class UserResponce(BaseModel):
    id: int
    name: str
    email: str

    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: str
    password: str