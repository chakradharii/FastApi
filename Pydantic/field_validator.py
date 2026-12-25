from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]
    
    @field_validator("email")
    @classmethod
    def validate_email(cls,value):
        vaild =["hdfc.com","axis.com"]
        domain_name = value.split("@")[-1]
        if domain_name not in vaild:
            raise ValueError("invalid email")  
        return value    

    @field_validator("name")
    @classmethod
    def validate_name(cls,value):
        value = value.upper()
        return value



def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'Divyakumar', 'email':'abc@axis.com', 'age': '22', 'weight': 68.2, 'married': False, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info) # validation -> type coercion

update_patient_data(patient1)