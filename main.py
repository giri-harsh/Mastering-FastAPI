from fastapi import FastAPI
from fastapi.responses import JSONResponse
from typing import Optional
from fastapi import Path
from fastapi import HTTPException
from fastapi import Query
import json
from typing import Annotated
from pydantic import BaseModel
from pydantic import computed_field,field_validator,Field
app = FastAPI()

class Patient(BaseModel):
    id : Annotated[str,[Field(...,description="Patient id",examples=['P001','P002'])]]
    name:str
    age:Annotated[int,Field(...,description='Enter age of patiend',gt=0,lt=101)] 
    gender :Annotated[str,Field(...,examples=['Male','Female'])]
    city:str
    height:float 
    weight:float
    # bmi:calc_bmi
    # verdict:calc_verdict

    @computed_field
    @property
    def calc_bmi(self)-> float:
        bmi = round(self.weight/(self.height)**2)
        return bmi

    @computed_field
    @property
    def calc_verdict(self)->str:
        if self.calc_bmi > 21:
            verdict = "obese"
            return verdict
        else :
            verdict = "normal"
            return verdict


class PatientUpdate(BaseModel):
    name:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None,gt=0,lt=101)]
    gender :Annotated[Optional[str],Field(default=None)]
    city :Annotated[Optional[str],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None)]
    weight:Annotated[Optional[float],Field(default=None)]

        

def load_data():
    with open(r"C:\Work\FastAPI\patients.json","r") as f:
        data = json.load(f)
    return data

def save_data(data ):
    with open(r"C:\Work\FastAPI\patients.json","w") as f:
        json.dump(data,f)


@app.get("/")
def hello():
    return {'message' : "Patient management sys api"}
@app.get("/about")
def about():
    return {"message":"fully functional api to manage patient data"}

@app.get("/view")
def view():
    data = load_data()
    return data

# Lecture 4

@app.get('/patient/{patient_id}')
def view_patient(patient_id:str = Path(...,description="Id of patient",example="P001")):
    # load all patients
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    else:
        raise HTTPException(status_code=404,detail="Error, not found")

# # sort patients 
# sort -> weight , height ,  bmi
# ascending , desc


@app.get('/sort')
def sort_patients(sort_by:str = Query(...,description="sort on height, weight, bmi"),
              order:str = Query('asc',description='sort in asc by default') ):
    valid_fields = ['height','weight','bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"Bad request / invalid field , Select from {valid_fields}")

    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, detail=f"Bad Request, select only from {'asc','desc'}")
    data = load_data()
    if order =='asc':
        sort_order = True
    elif order =='desc':
        sort_order = False
    sorted_data = sorted(data.values(),
                         key = lambda x:x.get(sort_by,0),reverse=sort_order)
    return sorted_data
    

# lecture 6 
@app.post('/create')
def add_pat(patient:Patient):

    #step 1 Load data
    data = load_data()

    #step 2 check for alr existing
    if patient.id in data:
        raise HTTPException(status_code=400,detail="Pat already exists")

    #step 3 add new pat in db
    data[patient.id]= patient.model_dump(exclude=['id'])

    #step 4 save data to fastapi
    
    save_data(data)
    return JSONResponse(status_code=201,content={'msg':'patient created suscessfully'})


#lecture 7 
@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    existing_patient_info = data[patient_id]

    updated_patient_info = patient_update.model_dump(exclude_unset=True)

    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value

    #existing_patient_info -> pydantic object -> updated bmi + verdict
    existing_patient_info['id'] = patient_id
    patient_pydandic_obj = Patient(**existing_patient_info)
    #-> pydantic object -> dict
    existing_patient_info = patient_pydandic_obj.model_dump(exclude='id')

    # add this dict to data
    data[patient_id] = existing_patient_info

    # save data
    save_data(data)

    return JSONResponse(status_code=200, content={'message':'patient updated'})

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):

    # load data
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    del data[patient_id]

    save_data(data)

    return JSONResponse(status_code=200, content={'message':'patient deleted'})
