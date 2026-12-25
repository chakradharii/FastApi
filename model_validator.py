from pydantic import BaseModel, EmailStr, model_validator
from typing import List, Dict

class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    married: bool
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode ="after")
    def check_emer(cls,model):
        if model.age > 60 and "emergency_contact" not in model.contact_details:
            raise ValueError("provide emergency contact details for age more than 60")
        return model


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'Divyakumar', 'email':'abc@axis.com', 'age': '22', 'weight': 68.2, 'married': False, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462','emergency':'235236'}}

patient1 = Patient(**patient_info) 

update_patient_data(patient1)