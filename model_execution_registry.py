from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Dict, Optional

from blight_model import build_blight_model
from delia_model import run_delia_model


@dataclass(frozen=True)
class ExecutionDefinition:
    model_id: str
    handler: Callable[..., Any]
    output_file: str
    enabled: bool = True
    description: str = ""

    def to_dict(self):
        return {
            "model_id": self.model_id,
            "output_file": self.output_file,
            "enabled": self.enabled,
            "description": self.description,
        }


class ModelExecutionRegistry:
    def __init__(self):
        self._executors: Dict[str, ExecutionDefinition] = {}

    def register(self, executor: ExecutionDefinition):
        if not isinstance(executor, ExecutionDefinition):
            raise TypeError("executor must be an ExecutionDefinition")
        self._executors[executor.model_id] = executor
        return executor

    def get(self, model_id: str) -> Optional[ExecutionDefinition]:
        return self._executors.get(model_id)

    def list_executors(self) -> Dict[str, ExecutionDefinition]:
        return dict(self._executors)

    def execute(self, *args, **kwargs: Any):
        if args:
            positional_model_id = args[0]
            if len(args) > 1:
                raise TypeError("execute() accepts at most one positional argument: model_id")
        else:
            positional_model_id = None

        keyword_model_id = kwargs.pop("model_id", None)

        if positional_model_id is not None and keyword_model_id is not None and positional_model_id != keyword_model_id:
            raise TypeError("execute() got multiple values for argument 'model_id'")

        model_id = positional_model_id if positional_model_id is not None else keyword_model_id

        if model_id is None:
            raise TypeError("execute() missing required argument: 'model_id'")

        executor = self.get(model_id)
        if executor is None:
            raise KeyError(f"Unknown model execution registry entry: {model_id}")
        if not executor.enabled:
            raise ValueError(f"Model execution is disabled for {model_id}")

        call_kwargs = dict(kwargs)
        call_kwargs["model_id"] = model_id
        return executor.handler(**call_kwargs)


MODEL_EXECUTION_REGISTRY = ModelExecutionRegistry()

MODEL_EXECUTION_REGISTRY.register(ExecutionDefinition(
    model_id="delia",
    handler=run_delia_model,
    output_file="delia.json",
    description="Existing Delia execution handler.",
))

MODEL_EXECUTION_REGISTRY.register(ExecutionDefinition(
    model_id="blight",
    handler=build_blight_model,
    output_file="blight.json",
    description="Existing Blight execution handler.",
))


def register(executor: ExecutionDefinition):
    return MODEL_EXECUTION_REGISTRY.register(executor)


def get(model_id: str):
    return MODEL_EXECUTION_REGISTRY.get(model_id)


def list_executors():
    return MODEL_EXECUTION_REGISTRY.list_executors()


def execute(model_id: str, **kwargs: Any):
    return MODEL_EXECUTION_REGISTRY.execute(model_id, **kwargs)


__all__ = [
    "ExecutionDefinition",
    "ModelExecutionRegistry",
    "MODEL_EXECUTION_REGISTRY",
    "register",
    "get",
    "list_executors",
    "execute",
]
