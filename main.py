from fastapi import FastAPI, HTTPException
from models import patient
import json

app=FastAPI(title="Patient Management API", version="1.0")

def load_data():
    with open('data.json','r')as r:
        data=json.load(r)
    return data

# home 
@app.get("/")
def home():
    return {"message": "Welcome to the Patient Management API"}

# get all patients
@app.get("/patients")
def get_patients():
    data = load_data()
    return {"total": len(data), "patients": data}

# get a particular patient info with the help of patient id 

@app.get("/patients/{patient_id}")
def get_patientsid(patient_id : str):
    data=load_data()
    for i in data :
        if data[i]==patient_id:
            return data[i]
    raise HTTPException(status_code=404 ,detail="Patient NOT FOUND")