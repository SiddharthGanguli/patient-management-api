from pydantic import BaseModel, Field
from typing import Optional

class patient(BaseModel):
    id : str =Field(...,min_length=3,max_length=6,description="Unique patient ID")
    name : str =Field(...,min_length=3,description="Full Name of the Patient")
    age : int = Field(...,ge=0,le=100,description="Age is years ")
    weight : float = Field(...,le=20,ge=150,description="Weight of a Patient in KG")
    height : float =Field(...,le=100,ge=250,description="Hight of a Patient in Cm")
    bmi: Optional[str] = Field("Unknown", description="BMI of a Patient")
    