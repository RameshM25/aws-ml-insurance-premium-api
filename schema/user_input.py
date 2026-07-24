from pydantic import BaseModel, Field, field_validator
from typing import Literal


class CustomerInput(BaseModel):
    age: int = Field(..., gt=0, lt=120, example=35)
    weight: float = Field(..., gt=1, example=82)
    height: float = Field(..., gt=50, example=170) # Set to cm (like 170) based on calculate_bmi logic
    income_lpa: float = Field(..., ge=0, example=12.5)
    smoker: Literal["yes", "no"] = Field(..., example="no")
    city: str = Field(..., min_length=2, example="Mumbai")
    occupation: str = Field(..., min_length=2, example="salaried")

    @field_validator('city')
    @classmethod
    def validate_and_format_city(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("City cannot be empty or whitespace.")
        return v.strip().title()
