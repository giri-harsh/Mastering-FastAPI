from pydantic import BaseModel
from pydantic import EmailStr
from pydantic import AnyUrl
from pydantic import Field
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
      name:Annotated[str, Field(max_length= 50, title='Enter Name of Patient',description='please input name of the patient according to adhar card',examples=['ha','rs','hg'])]
      email:EmailStr = 'abc@abc.com'
      age:int
      url: AnyUrl
      weight:Annotated[float,Field(gt=0,strict = True)] # allows us for custom constraints for our model
      # also allows to supress pydantic dynamic typing 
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
        'email':'har@gmail.com',
        'url':'https://linkedin.com/in',
        "allergies":['pollen','dust','bullshit'],
        'contact_details':{'phone':'123654'}}
pat1 = Patient(**info)

insert_data(pat1)

