# from pydantic import BaseModel

# class Student(BaseModel):
#     # optional 
#     name: str = 'shishir'    # pass default value
# # student_data = {'name': 'shishir'}

# student_data = {}
# student = Student(**student_data)
# print(student)
# # print(type(student))
# print(student.name)


# -------------> Optional -------------->
# from pydantic import BaseModel
# from typing import Optional

# class Student(BaseModel):

#     name: str = 'shishir'    # pass default value
#     age: Optional[int] = None
# student_data = {'age':20}
# student = Student(**student_data)
# print(student)


# -------------> Coerce -------------->
from pydantic import BaseModel,EmailStr,Field       # pip install "pydantic[email]"
from typing import Optional

class Student(BaseModel):

    name: str = 'shishir'    # pass default value
    age: Optional[int] = None
    email: EmailStr     # the EmailStr is a type of validator
    cgpa: float = Field(gt=0, lt=10, default = 5,description="A decimal representation of CGPA")     # the Field is a type of validator

student_data = {'age':'20','email':'abc@gmail.com'}    # age output still getting integer value(pydantic automatically work)
student = Student(**student_data)
student_dict = dict(student)
print(student_dict['age'])