import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR))

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home_endpoint():
    response = client.get("/")
    
    assert response.status_code == 200
    assert "running" in response.json()["message"].lower()

def test_prediction_endpoint():
    request_data = {
        "request_id": "SR999999",
        "created_at_ist": "2026-12-01 10:30:00",
        "channel": "WhatsApp",
        "product_family": "Water Purifier",
        "warranty_status": "In Warranty",
        "request_text": "My water purifier is leaking and not working properly.",
        "source": "CRM"
    }
    
    response = client.post("/predict", json=request_data)
    
    assert response.status_code == 200
    
    result = response.json()
    
    assert result["request_id"] == "SR999999"
    
    assert result["predicted_team"] in [
        "Installs & Demo",
        "Repairs",
        "Filters & Consumables",
        "Billing",
        "Returns & Replacement",
        "Warranty Claims",
        "Product Advice"
    ]
    
    assert 0 <= result["confidence"] <= 1
    assert isinstance(result["reasons"], list)
    assert len(result["reasons"]) > 0

if __name__ == "__main__":
    test_home_endpoint()
    test_prediction_endpoint()
    
    print("All API tests passed successfully!")
