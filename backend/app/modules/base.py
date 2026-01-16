from abc import ABC, abstractmethod
from typing import Dict, Any

class AnalysisModule(ABC):
    key: str

    @abstractmethod
    def build_prompts(self, language: str, text: str, stats: Dict[str, Any]) -> tuple[str, str]:
        raise NotImplementedError
