from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class Student (BaseModel):
    name :str
    age :Optional[int]=None
    email :EmailStr
    cgpa :float =Field(gt=0,lt=10)

Student1 =Student(name ="Abhiraj",age =20,email="abc13@gmail.com",cgpa =12)

print(Student1.name)