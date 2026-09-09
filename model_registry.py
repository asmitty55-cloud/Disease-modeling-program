from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, Optional


@dataclass(frozen=True)
class ModelDefinition:
    id: str
    name: str
    output_file: str
    enabled: bool = True
    description: str = ""

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "output_file": self.output_file,
            "enabled": self.enabled,
            "description": self.description,
        }


class ModelRegistry:
    def __init__(self):
        self._models: Dict[str, ModelDefinition] = {}

    def register(self, model: ModelDefinition):
        if not isinstance(model, ModelDefinition):
            raise TypeError("model must be a ModelDefinition")

        self._models[model.id] = model
        return model

    def get(self, model_id: str) -> Optional[ModelDefinition]:
        return self._models.get(model_id)

    def list_models(self) -> Dict[str, ModelDefinition]:
        return dict(self._models)

    def allowed_models(self) -> Dict[str, str]:
        return {
            model_id: definition.output_file
            for model_id, definition in self._models.items()
            if definition.enabled
        }

    def model_labels(self) -> Dict[str, str]:
        return {
            model_id: definition.name
            for model_id, definition in self._models.items()
            if definition.enabled
        }


MODEL_REGISTRY = ModelRegistry()

MODEL_REGISTRY.register(ModelDefinition(
    id="blight",
    name="Potato late blight",
    output_file="blight.json",
    description="Potato late blight risk model.",
))

MODEL_REGISTRY.register(ModelDefinition(
    id="delia",
    name="Cabbage root maggot / Delia radicum",
    output_file="delia.json",
    description="Cabbage root maggot / Delia radicum seasonal degree-day model.",
))

ALLOWED_MODELS = MODEL_REGISTRY.allowed_models()
MODEL_LABELS = MODEL_REGISTRY.model_labels()

__all__ = [
    "ModelDefinition",
    "ModelRegistry",
    "MODEL_REGISTRY",
    "ALLOWED_MODELS",
    "MODEL_LABELS",
    "register",
    "get",
    "list_models",
]


def register(model: ModelDefinition):
    return MODEL_REGISTRY.register(model)


def get(model_id: str):
    return MODEL_REGISTRY.get(model_id)


def list_models():
    return MODEL_REGISTRY.list_models()
