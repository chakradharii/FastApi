
import json
from pydantic import BaseModel,Field,computed_field
from fastapi import FastAPI, Path ,HTTPException,Query 
from fastapi.responses import JSONResponse
from typing import Annotated,Literal

class Patient(BaseModel):
    id: Annotated[str, Field(..., description ="The ID of the patient", example ="P001")]
    name:Annotated[str, Field(..., description ="The name of the patient", example ="John Doe")]
    city:Annotated[str,Field(..., description ="The city of the patient", example ="Ahmedabad")]
    age:Annotated[int,Field(..., description ="The age of the patient", example ="25")]
    gender:Annotated[Literal["Male","Female","Others"],Field(..., description ="The gender of the patient", example ="Male")]
    height:Annotated[float,Field(..., description ="The height of the patient", example ="170")]
    weight:Annotated[float,Field(..., description ="The weight of the patient", example ="70")]
    # bmi:float=Annotated[float,Field(..., description ="The bmi of the patient", example ="24.2")]
    # verdict:str=Annotated[str,Field(..., description ="The verdict of the patient", example ="Normal")]


    @computed_field
    @property
    def bmi(self)-> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi

    @computed_field
    @property
    def verdict(self)-> str:
        
        if self.bmi < 18.5:
            return "under weight"
        elif self.bmi < 25:
            return "normal"
        elif self.bmi < 50:
            return "obese"
        else:
            return "morbidly obesse"




app = FastAPI()
def read_data():
    with open ('patients.json',"r") as f:
        data = json.load(f)
    return data

def save_data(data):
    with open ('patients.json',"w") as f:
        json.dump(data,f)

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

@app.post('/create')
def create_patient(patient:Patient):
    #load the data from json we have already created a function for that so...
    data = read_data()

    #check if the data alredy exists
    if patient.id in data:
        raise HTTPException(status_code = 400, detail = "patient already exists")
    
    #new patient add to the database
    data[patient.id] = patient.model_dump(exclude = ["id"])

    save_data(data)

    return JSONResponse(status_code = 201,content = {"message":"patient created successfully"})