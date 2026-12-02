from pydantic import BaseModel, Field
from typing import Literal


class ChurnPrediction(BaseModel):

    churn_probability: float = Field(ge=0, le=100)

    churn_prediction: Literal[0, 1]

    churn_status: Literal[
        "Likely to Churn",
        "Unlikely to Churn"
    ]

    risk_level: Literal[
        "Low Risk",
        "Medium Risk",
        "High Risk"
    ]

    monthly_charges: float

    annual_revenue: float

    expected_monthly_revenue_at_risk: float


class PredictionResponse(BaseModel):

    response: ChurnPrediction