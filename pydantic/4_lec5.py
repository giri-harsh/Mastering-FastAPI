from pydantic import model_validator
from pydantic import computed_field
from pydantic import BaseModel
from pydantic import EmailStr
from typing import List,Dict


# computed field
class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    height:float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def calc_bmi(self)->float:
        bmi =round(self.weight / (self.height**2),2) 
        return bmi

    
def insert_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print(pat1.calc_bmi)
    print("inserted")

info = {'name':'o teri',
        'age':65,
        'weight':66.5,
        'height': 1.75,
        'married':False,
        'email':'har@icic.com',
        'url':'https://linkedin.com/in',
        "allergies":['pollen','dust','bullshit'],
        'contact_details':{'phone':'123654',
                           'emergency':'abc'}}
pat1 = Patient(**info)

insert_data(pat1)

