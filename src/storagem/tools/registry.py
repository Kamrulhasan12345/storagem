from dataclasses import dataclass
from typing import Callable, Dict, Type

from pydantic import BaseModel


@dataclass(frozen=True)
class ToolSpec:
    name: str
    core_func: Callable  # signature: (client, **tool_args) -> result
    input_model: Type[BaseModel] | None
    description: str


TOOL_REGISTRY: Dict[str, ToolSpec] = {}


def register_tool(
    name: str,
    description: str,
    input_model: Type[BaseModel] | None = None,
):
    def decorator(func: Callable):
        TOOL_REGISTRY[name] = ToolSpec(name, func, input_model, description)
        return func

    return decorator
