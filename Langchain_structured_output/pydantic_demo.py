from pydantic import BaseModel,EmailStr, Field
from typing import Optional


class Student(BaseModel):

    name: str = "teja"
    age: Optional[int] = None
    email: EmailStr
    cgpa: float = Field(gt=0 , lt =10 , default =5, description= " A decimal value representing cgpa")


new_student = {"name":"navateja", "age":"20", "email":"abc@gmail.com"}

student = Student(**new_student)

print(student)
