from pydantic import model_validator
from pydantic import BaseModel
from pydantic import EmailStr
from typing import List,Dict

#lecture 5 
#  -> model validator
#  task : if age > 60 contact must have emergency contact number

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def valid_emergency_contact(self):
        if self.age > 60 and 'emergency' not in self.contact_details:
            raise ValueError("patient over 60 must have emergency contact")
        return self

def insert_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

info = {'name':'o teri',
        'age':65,
        'weight':66.5,
        'married':False,
        'email':'har@icic.com',
        'url':'https://linkedin.com/in',
        "allergies":['pollen','dust','bullshit'],
        'contact_details':{'phone':'123654',
                           'emergency':'abc'}}
pat1 = Patient(**info)

insert_data(pat1)

