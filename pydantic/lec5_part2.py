from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import AnyUrl
from pydantic import Field
from pydantic import field_validator
from typing import List
from typing import Dict
from typing import Optional
from typing import Annotated

# Lecture 5 
# field validators
# custom datatypes
# custom datavalidation
# custom transformation
class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

# task to check if email have "@hdfc.com" if not we raise error
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        valid_domains = ['hdfc.com', 'icic.com']
        domain_name = value.split('@')[-1]

        if domain_name not in valid_domains:
            raise ValueError("Not a valid domain name")
        else:
            return value
#capitalise every word 
    @field_validator('name')
    @classmethod
    def capitalize_name(cls,value):
        return value.upper().strip()
# check age btw 0-100 or  not
@field_validator('age',mode='before')
@classmethod
def check_age(cls,value):
    if 0<value<100:
        return value
    else: 
        raise ValueError ("age should be btw 0 and 100")

def insert_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

info = {'name':'o teri',
        'age':20,
        'weight':66.5,
        'married':False,
        'email':'har@icic.com',
        'url':'https://linkedin.com/in',
        "allergies":['pollen','dust','bullshit'],
        'contact_details':{'phone':'123654'}}
pat1 = Patient(**info)

insert_data(pat1)

