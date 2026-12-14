from pydantic import BaseModel
from typing import List
from typing import Dict
from typing import Optional

# Lecture 5 

class Patient(BaseModel):
      name:str
      age:int
      weight:float
      married:bool = False # we can set default value if we do not fill some value we can use default values here
      allergies:Optional[List[str]] = None # all other are required this is optional and we have to provided a default value for optional fields
      contact_details : Dict[str,str]

def insert_data(patient : Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

info = {'name':'h',
        'age':20,
        'weight':66.5,
        'married':False,
        "allergies":['pollen','dust','bullshit'],
        'contact_details':{'email':'abc@abc',
                           'phone':'123654'}}
pat1 = Patient(**info)

insert_data(pat1)

