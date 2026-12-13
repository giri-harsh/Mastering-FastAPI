from fastapi import FastAPI
from fastapi import Path
from fastapi import HTTPException
from fastapi import Query
import json
app = FastAPI()

def load_data():
    with open(r"C:\Work\FastAPI\patients.json","r") as f:
        data = json.load(f)
    return data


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
    

# lecture 5
