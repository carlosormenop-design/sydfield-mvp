from typing import Dict, List
from .base import AnalysisModule
from .syd_field import SydFieldModule

class ModuleRegistry:
    def __init__(self):
        self._modules: Dict[str, AnalysisModule] = {}
        self.register(SydFieldModule())

    def register(self, module: AnalysisModule):
        self._modules[module.key] = module

    def get(self, key: str) -> AnalysisModule:
        return self._modules[key]

    def list(self) -> List[str]:
        return list(self._modules.keys())

registry = ModuleRegistry()
