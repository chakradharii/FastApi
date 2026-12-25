from pydantic import BaseModel,EmailStr,AnyUrl,Field 
from typing import List, Dict,Optional,Annotated


class patient (BaseModel):
    name :Annotated[str, Field(max_length=50 ,Title = "name of the patients", description="Give the name of the patients here it should be a string so be carefull",examples="divyakumar patel")]
    email : Annotated[EmailStr, Field(max_length=50 ,Title = "email of the patients", description="Give the email of the patients here it should be a string so be carefull",examples="xyz@gmail.com")]
    instagram : Annotated[AnyUrl, Field(max_length=50 ,Title = "instagram of the patients", description="Give the instagram of the patients here it should be a string so be carefull",examples="https://instagram.com/example")]
    age : int = Field(gt=0 , lt=120,description="Give the age of the patients here it should be a number so be carefull",examples=22)
    weight : int = Field(gt=0 , lt=250,description="Give the weight of the patients here it should be a number so be carefull",examples=68)
    married: Annotated[bool, Field(description="Give the married status of the patients here it should be a boolean so be carefull",examples=False)]
    contact_details: Annotated[Dict[str, str], Field(description="Give the contact details of the patients here it should be a dictionary so be carefull",examples={"Phone":"123123123"})]
    allergies: Annotated[Optional[List[str]], Field(description="Give the allergies of the patients here it should be a list so be carefull",examples=["Peanut Allergy" , "Pollen Allergy"])] = None

def insert_patient_info(patient : patient):
    print(patient.name)
    print(patient.age)


patient_info = {"name": "Divyakumar Patel" ,"email" :"xyz@gmail.com" , "instagram" : "https://instagram.com/example" , "age" : 22 , "weight" :68, "married" : False , "contact_details" : {  "Phone":"123123123"},"allergies" : ["Peanut Allergy" , "Pollen Allergy"]}
patient1 = patient(**patient_info)
insert_patient_info(patient1)
