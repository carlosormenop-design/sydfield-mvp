import json
from .base import AIService

class StubAIService(AIService):
    async def complete(self, system_prompt: str, user_prompt: str) -> str:
        demo = {
            "overall_score": 62,
            "assumptions": [
                "Demo stub response (no real model).",
                "No page breaks detected. Estimated pages via ~250 words/page; 1 page ≈ 1 minute."
            ],
            "structure": {
                "act1": {
                    "score": 60, "found": True,
                    "summary": "Setup present but goal/conflict clarity varies.",
                    "expected_range_minutes": "0–25",
                    "detected_location_minutes": "≈0–20",
                    "evidence": [{"quote": "…", "location_hint": "approx. early section"}],
                    "alerts": ["Protagonist objective not explicit early enough."]
                },
                "plot_point_1": {
                    "score": 55, "found": False,
                    "summary": "No clear Plot Point 1 detected.",
                    "expected_range_minutes": "20–30",
                    "detected_location_minutes": None,
                    "evidence": [],
                    "alerts": ["Missing or weak commitment event that changes direction."]
                },
                "act2": {
                    "score": 65, "found": True,
                    "summary": "Obstacles appear, but escalation is uneven.",
                    "expected_range_minutes": "30–90",
                    "detected_location_minutes": "≈25–85",
                    "evidence": [],
                    "alerts": []
                },
                "midpoint": {
                    "score": 58, "found": False,
                    "summary": "No distinct midpoint turn found.",
                    "expected_range_minutes": "≈55–65",
                    "detected_location_minutes": None,
                    "evidence": [],
                    "alerts": ["Add an irreversible turn or reorientation mid-Act II."]
                },
                "plot_point_2": {
                    "score": 60, "found": True,
                    "summary": "A late event hints at Act III entry.",
                    "expected_range_minutes": "85–95",
                    "detected_location_minutes": "≈88–92",
                    "evidence": [],
                    "alerts": ["Clarify how this event forces the final resolution."]
                },
                "act3": {
                    "score": 70, "found": True,
                    "summary": "Climax/resolution exist; payoff could be sharper.",
                    "expected_range_minutes": "90–120",
                    "detected_location_minutes": "≈92–110",
                    "evidence": [],
                    "alerts": []
                }
            },
            "issues": [
                {"severity": "high", "message": "Plot Point 1 not clearly identifiable.", "evidence": []}
            ],
            "recommendations": [
                {
                    "priority": 1,
                    "title": "Design a decisive Plot Point 1",
                    "steps": [
                        "Create an external event that changes the story direction.",
                        "Make the protagonist commit (cannot go back).",
                        "Echo the new goal explicitly in the next 2–3 scenes."
                    ]
                }
            ]
        }
        return json.dumps(demo, ensure_ascii=False)
