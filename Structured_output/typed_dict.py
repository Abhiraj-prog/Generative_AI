from typing import TypedDict

class Person(TypedDict):
    name: str
    age: int
    email: str

new_person : Person ={'name' : 'Abhiraj' ,'age' :20 ,'email' : 'abhi2feb012@gmail.com'}

print(new_person)