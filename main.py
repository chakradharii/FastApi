import json
from pydantic import BaseModel
from fastapi import FastAPI, Path ,HTTPException,Query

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
def get_patient_by_id(patient_id:str = Path(..., description = "The ID of the patient to retrieve" , example = "P001")):
    data = read_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code = 404 , detail = "patient not found")
    
@app.get('/sort')
def sort (sort_by: str = Query(..., description ="sort by height, weight, or bmi", example = "height"), order: str= Query(..., description ="order to sort", example = "asc")):
    valid_fields = ["bmi","height","weight"]
    valid_order = ["asc","desc"]
    
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail = f"sort by must be one of the following{valid_fields} ")
    if order not in valid_order:
        raise HTTPException(status_code=400, detail = f"sort by must be one of the following{valid_order} ")

    data = read_data()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(data.values(),key = lambda x: x.get(sort_by,0),reverse = sort_order)
    return sorted_data

