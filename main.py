from fastapi import FastAPI, HTTPException
from schema.user_input import CustomerInput
from schema.prediction_response import PremiumPredictionResponse

# Import our separated logic
from model.predict import (
    classification_model, 
    regression_model, 
    model_info, 
    create_model_input, 
    build_risk_reasons
)

app = FastAPI(
    title="Advanced Insurance Premium Intelligence API",
    description="Predicts estimated annual premium amount and premium risk category.",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Advanced Insurance Premium Intelligence API is running.",
        "docs": "Visit /docs for Swagger UI.",
        "model_info": model_info,
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "model_loaded": classification_model is not None,
        "model_version": model_info.get("version", "unknown") if model_info else "unknown",
    }

@app.post("/predict", response_model=PremiumPredictionResponse)
def predict_premium(customer: CustomerInput):
    # Check if models loaded successfully on startup
    if classification_model is None or regression_model is None:
        raise HTTPException(status_code=500, detail="Model not loaded. Please ensure model/model.pkl exists.")

    input_data = customer.model_dump()

    # Wrapped in a try/except to catch any calculation or dataframe errors safely
    try:
        input_df, calculated_features = create_model_input(input_data)

        estimated_premium = regression_model.predict(input_df)[0]
        estimated_premium = round(float(estimated_premium), 2)

        premium_category = classification_model.predict(input_df)[0]
        probabilities = classification_model.predict_proba(input_df)[0]
        class_names = classification_model.classes_

        confidence_scores = {
            class_names[i]: round(float(probabilities[i]), 4)
            for i in range(len(class_names))
        }
        confidence = round(confidence_scores[premium_category] * 100, 2)

        return {
            "estimated_annual_premium": estimated_premium,
            "premium_category": premium_category,
            "confidence_percent": confidence,
            "calculated_features": calculated_features,
            "risk_reasons": build_risk_reasons(input_data, calculated_features),
            "confidence_scores": confidence_scores,
        }
    except Exception as e:
        # If anything breaks, return a clean 500 error instead of crashing the server
        raise HTTPException(status_code=500, detail=f"Prediction calculation failed: {str(e)}")