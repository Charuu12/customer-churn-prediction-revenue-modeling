from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from schema.user_input import UserInput
from schema.prediction_response import PredictionResponse

from model.predict import predict_output, model, MODEL_VERSION


# ---------------------------------
# FastAPI Application
# ---------------------------------

app = FastAPI(
    title="Customer Churn Prediction API",
    description="Predict customer churn and estimate revenue at risk.",
    version=MODEL_VERSION
)


# ---------------------------------
# CORS Configuration
# ---------------------------------

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------------
# Home Endpoint
# ---------------------------------

@app.get("/")
def home():

    return {
        "message": "Welcome to Customer Churn Prediction API",
        "version": MODEL_VERSION,
        "docs": "/docs"
    }


# ---------------------------------
# Health Check Endpoint
# ---------------------------------

@app.get("/health")
def health_check():

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Model is not loaded."
        )

    return {
        "status": "healthy",
        "model_loaded": True,
        "model_version": MODEL_VERSION
    }


# ---------------------------------
# Prediction Endpoint
# ---------------------------------

@app.post(
    "/predict",
    response_model=PredictionResponse
)
def predict_churn(data: UserInput):

    try:

        # Convert Pydantic input into dictionary
        input_data = data.model_dump()

        # Generate prediction
        prediction = predict_output(input_data)

        return {
            "response": prediction
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Prediction failed: {str(e)}"
        )