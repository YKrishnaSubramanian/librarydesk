from datetime import date
from typing import Optional
from pydantic import BaseModel , EmailStr, Field,ConfigDict

class UserCreate(BaseModel):
    name : str = Field(min_length=5,max_length= 120)
    email : EmailStr
    password : str = Field(min_length=8,max_length=30)


class UserOut(BaseModel):
        model_config = ConfigDict(from_attributes=True)
        id : int
        name : str
        email : str
        role : str

class Token(BaseModel):
      access_token : str
      token_type : str = "bearer"




class BookCreate(BaseModel):
      title : str = Field(min_length=1,max_length=80)
      author : str = Field(min_length=2, max_length=80)
      isbn : str = Field(min_length=2, max_length=80)
      copies_total :int = Field(le=100,ge=1)


class BookUpdate(BaseModel):
      title : Optional[str] = Field(default=None,min_length=1,max_length=80)
      author : Optional[str] = Field(default=None,min_length=1,max_length=80)


class BookOut(BaseModel):
      model_config = ConfigDict(from_attributes=True)

      id : int
      title : str
      author : str
      isbn : str
      copies_total : int
      copies_available : int


class LoanOut(BaseModel):
      model_config = ConfigDict(from_attributes=True)

      id : int
      user_id : int
      borrowed_on : date
      due_on : date
      returned_on : Optional[date]= None
      fine : int
      book : BookOut