from fastapi import FastAPI
from fastapi import Path
from fastapi import HTTPException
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
