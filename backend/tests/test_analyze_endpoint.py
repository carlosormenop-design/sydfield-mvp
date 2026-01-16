import os
from fastapi.testclient import TestClient

os.environ["AI_PROVIDER"] = "stub"

from app.main import app

client = TestClient(app)

def test_analyze_with_text():
    r = client.post("/api/analyze", data={
        "language": "es",
        "consent_store_excerpt": "false",
        "text": ("Este es un guion de prueba. " * 50)
    })
    assert r.status_code == 200
    data = r.json()
    assert "analysis_id" in data
    assert "result" in data
    assert "overall_score" in data["result"]
