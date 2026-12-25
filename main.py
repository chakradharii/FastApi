import json

from fastapi import FastAPI
app = FastAPI()
def read_data():
    with open ('patients.json',"r") as f:
        data = json.load(f)
    return data

@app.get("/")
def hello():
    return {"msg":"hello world"}

@app.get('/home')
def home():
    return {"msg":"Home Page"}

@app.get('/patients')
def get_patients():
    data = read_data()

    return data

@app.get('/patients/{patient_id}')
def get_patient_by_id(patient_id:str):
    data = read_data()
    if patient_id in data:
        return data[patient_id]
    
    return {"There is no patient id with number " + patient_id + "."}