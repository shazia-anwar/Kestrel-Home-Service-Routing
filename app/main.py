from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = PROJECT_DIR / "src"

sys.path.append(str(SRC_DIR))

from predict import predict_team

# Create FastAPI application
app = FastAPI(
    title="Kestrel Home Service Routing API",
    description="AI-powered service request routing system",
    version="1.0.0"
)

# Request data structure
class ServiceRequest(BaseModel):
    request_id: str
    created_at_ist: str
    channel: str
    product_family: str
    warranty_status: str
    request_text: str
    source: str

@app.get("/")
def home():
    return {
        "message": "Kestrel Home Service Routing API is running"
    }

@app.post("/predict")
def predict(request: ServiceRequest):

    try:
        request_data = request.model_dump()
        
        result = predict_team(request_data)
        
        return result
    
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )
