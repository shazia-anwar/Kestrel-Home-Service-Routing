import joblib

from pathlib import Path
import pandas as pd

from data_preprocessing import prepare_features
from explain_prediction import explain_prediction

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = PROJECT_DIR / "models"

# Load trained model
model = joblib.load(MODEL_DIR / "best_model.pkl")

def predict_team(request):
    """
    Predict service team and explain the prediction.
    """
    
    input_df = pd.DataFrame([request])
    
    features = prepare_features(input_df)
    
    predicted_team = model.predict(features)[0]
    
    probabilities = model.predict_proba(features)[0]
    
    confidence = max(probabilities)
    
    prediction = {
        "request_id": request.get("request_id", "NEW_REQUEST"),
        "predicted_team": predicted_team,
        "confidence": round(float(confidence), 4)
    }
    
    explanation = explain_prediction(request, prediction)
    
    return {
        **prediction,
        "reasons": explanation["reasons"]
    }

if __name__ == "__main__":
    sample_request = {
        "request_id": "SR999999",
        "created_at_ist": "2026-12-01 10:30:00",
        "channel": "WhatsApp",
        "product_family": "Water Purifier",
        "warranty_status": "In Warranty",
        "request_text": "My water purifier is leaking and not working properly.",
        "source": "CRM"
    }
    
    result = predict_team(sample_request)
    
    print("\n========== PREDICTION RESULT ==========")
    print("Request ID:", result["request_id"])
    print("Predicted Team:", result["predicted_team"])
    print("Confidence:", result["confidence"])
    
    print("\nEmployee-readable reasons:")
    
    for reason in result["reasons"]:
        print("-", reason)
