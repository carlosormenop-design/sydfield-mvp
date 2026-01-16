from app.schemas import SydFieldResult

def test_schema_validates_minimal():
    payload = {
        "overall_score": 50,
        "assumptions": ["Assumption A"],
        "structure": {
            "act1": {"score": 50, "found": False, "summary": "n/a", "expected_range_minutes": "0–25", "detected_location_minutes": None, "evidence": [], "alerts": []},
            "plot_point_1": {"score": 50, "found": False, "summary": "n/a", "expected_range_minutes": "20–30", "detected_location_minutes": None, "evidence": [], "alerts": []},
            "act2": {"score": 50, "found": False, "summary": "n/a", "expected_range_minutes": "30–90", "detected_location_minutes": None, "evidence": [], "alerts": []},
            "midpoint": {"score": 50, "found": False, "summary": "n/a", "expected_range_minutes": "≈55–65", "detected_location_minutes": None, "evidence": [], "alerts": []},
            "plot_point_2": {"score": 50, "found": False, "summary": "n/a", "expected_range_minutes": "85–95", "detected_location_minutes": None, "evidence": [], "alerts": []},
            "act3": {"score": 50, "found": False, "summary": "n/a", "expected_range_minutes": "90–120", "detected_location_minutes": None, "evidence": [], "alerts": []}
        },
        "issues": [],
        "recommendations": [{"priority": 3, "title": "Fix X", "steps": ["Do A", "Do B"]}]
    }
    SydFieldResult.model_validate(payload)
