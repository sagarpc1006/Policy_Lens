import pickle
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator, computed_field
from typing import Annotated, Literal
import pandas as pd

# Model Version 
Model_version='1.0.0'

MODEL_PATH = Path(__file__).with_name("model.pkl")

with MODEL_PATH.open("rb") as file:
    model = pickle.load(file)

# Cities tier 

tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]

tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]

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

    # Field validator on city to make first letter capital 
    @field_validator('city')
    @classmethod
    def normalize_city(cls, v: str) -> str:
        v=v.strip().title()
        return v
    
    # BMI computed field
    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / self.height**2, 2)

    # Age group computed field
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        else:
            return "senior"

    # Lifestyle computed field
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"

    # City tier computed field
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1 
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3


class PredictionDetails(BaseModel):
    predicted_category: str
    confidence: float
    class_probabilities: dict[str, float]


class PredictionResponse(BaseModel):
    response: PredictionDetails


# API Calling for prediction using POST method

app=FastAPI()

@app.post('/predict', response_model=PredictionResponse)
def model_predict(data: UserInput) -> PredictionResponse:

    user_input = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])

    prediction = str(model.predict(user_input)[0])
    probabilities = model.predict_proba(user_input)[0]
    class_probabilities = {
        str(category): float(probability)
        for category, probability in zip(model.classes_, probabilities)
    }

    return PredictionResponse(
        response=PredictionDetails(
            predicted_category=prediction,
            confidence=class_probabilities[prediction],
            class_probabilities=class_probabilities,
        )
    )

# For Human 
@app.get('/')
def home():
    return {'message':'Insurance Premium Prediction API'}

# For machine readable
@app.get('/health')
def health_check():
    return {
        'status':'OK',
        'version':Model_version,
        'model_loaded':model is not None
    }


        
