from pydantic import BaseModel,EmailStr,AnyUrl,Field 
from typing import List, Dict,Optional


class patient (BaseModel):
    name :str = Field(max_length=50)
    email : EmailStr
    instagram : AnyUrl
    age : int = Field(gt=0 , lt=120)
    weight : int = Field(gt=0 , lt=250)
    married: bool = False
    contact_details: Dict[str, str]
    allergies: Optional[List[str]]= None

def insert_patient_info(patient : patient):
    print(patient.name)
    print(patient.age)


patient_info = {"name": "Divyakumar Patel" ,"email" :"xyz@gmail.com" , "instagram" : "https://instagram.com/example" , "age" : 22 , "weight" :68, "married" : False , "contact_details" : {  "Phone":"123123123"},"allergies" : ["Peanut Allergy" , "Pollen Allergy"]}
patient1 = patient(**patient_info)
insert_patient_info(patient1)