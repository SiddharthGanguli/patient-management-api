from fastapi import FastAPI, HTTPException ,Path
from models import patient
import json

app=FastAPI(title="Patient Management API", version="1.0")

def load_data():
    with open('data.json','r')as r:
        data=json.load(r)
    return data

# home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to the Patient Management API"}

# get all patients endpoint
@app.get("/patients")
def get_patients():
    data = load_data()
    return {"total": len(data), "patients": data}

# particular patient detail endpoint
# get a particular patient info with the help of patient id 

@app.get("/patients/{patient_id}")
def get_patientsid(patient_id : str =Path(...,description="Please fill with valid patient id",example="P001")):
    data=load_data()
    for i in data :
        if i['id']==patient_id:
            return i
    raise HTTPException(status_code=404 ,detail="Patient NOT FOUND")


# Adding New patient 

 