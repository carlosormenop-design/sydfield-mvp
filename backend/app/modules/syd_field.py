from typing import Dict, Any
from .base import AnalysisModule

SCHEMA_SNIPPET = '''
{
  "overall_score": 0-100,
  "assumptions": [...],
  "structure": {
    "act1": {...},
    "plot_point_1": {...},
    "act2": {...},
    "midpoint": {...},
    "plot_point_2": {...},
    "act3": {...}
  },
  "issues": [{"severity":"low|med|high","message":"","evidence":[{"quote":"","location_hint":""}]}],
  "recommendations": [{"priority":1-5,"title":"","steps":[...]}]
}
'''.strip()

class SydFieldModule(AnalysisModule):
    key = "syd_field"

    def build_prompts(self, language: str, text: str, stats: Dict[str, Any]) -> tuple[str, str]:
        lang_name = "Spanish" if language == "es" else "English"

        system = f"""
You are a senior screenplay analyst. Output MUST be STRICT JSON only.
No markdown. No extra keys. No trailing comments. No explanations outside JSON.

You must evaluate the script using Syd Field's paradigm, in {lang_name}.
You MUST include evidence quotes from the provided script text, with location_hint like:
"approx. minute 12", "near 1/3 of text", "middle section", etc.

If something is not found, set found=false, score low, and add alerts + an issue if severe.
""".strip()

        user = f"""
TASK:
Analyze the following script text according to Syd Field structure:
Act I (Setup), Plot Point 1, Act II (Confrontation), Midpoint, Plot Point 2, Act III (Climax/Resolution).

REQUIREMENTS:
- Estimate pages/minutes: 1 page ≈ 1 minute.
- If no page breaks exist, use word-count estimation and state assumptions.
- Provide section scores 0-100 and overall_score 0-100.
- Provide evidence quotes (short fragments) for each found section.
- Provide issues with severity and evidence.
- Provide actionable recommendations with steps.

SCRIPT STATS:
- words={stats["words"]}
- estimated_pages={stats["estimated_pages"]:.1f}
- estimated_minutes={stats["estimated_minutes"]:.1f}
- assumption_note={stats["assumption_note"]}

OUTPUT JSON SCHEMA (strict):
{SCHEMA_SNIPPET}

SCRIPT TEXT (analyze this):
"""\n{text}\n"""
""".strip()

        return system, user
