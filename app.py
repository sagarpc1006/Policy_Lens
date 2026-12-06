import pickle
from fastapi import FastAPI,Path,Query,HTTPException
from fastapi.responses import JSONResponse
import json 
from pydantic import BaseModel,Field,EmailStr, AnyUrl, HttpUrl,field_validator,model_validator,computed_field
from typing import Annotated,Literal,Optional

# Import the ML Model 

with open('model.pkl','rb') as file:
    model=pickle.load(file)

# Create Pydantic Base Model For Data Validation

class UserInput(BaseModel):

    age:Annotated[int,Field(..., description='Age of the patient',examples=[20],gt=0,lt=120)]

    height:Annotated[float,Field(..., description='Height of the patient in mtrs',examples=[1.2],gt=0,lt=2.5)]

    weight:Annotated[float,Field(..., description='Weight of the patient in kg',examples=[50],gt=0,lt=120)]

    income_lpa:Annotated[float,Field(..., description='Income of the patient in LPA',examples=[6],gt=0)]

    smoker:Annotated[bool,Field(..., description='If patient is smoker then True, else False')]

    city:Annotated[str,Field(..., description='City where the patient belongs to',examples=['Pune'])]

    occupation:Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'],
       Field(..., description='Occupation of the patient')]

