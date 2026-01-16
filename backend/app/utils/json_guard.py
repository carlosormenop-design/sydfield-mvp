import json
from typing import Type, Tuple
from pydantic import BaseModel

def extract_json_strict(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("{") and raw.endswith("}"):
        return raw
    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1 or end <= start:
        raise ValueError("No JSON object found in model output.")
    return raw[start:end+1].strip()

def validate_model_json(raw: str, model: Type[BaseModel]) -> Tuple[BaseModel, str]:
    json_str = extract_json_strict(raw)
    data = json.loads(json_str)
    obj = model.model_validate(data)
    normalized = json.dumps(obj.model_dump(), ensure_ascii=False)
    return obj, normalized
