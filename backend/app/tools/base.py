from abc import ABC, abstractmethod


class BaseTool(ABC):
    """Every tool subclasses this. The registry auto-discovers subclasses."""

    name: str = "unnamed_tool"
    description: str = ""
    parameters: dict = {"type": "object", "properties": {}}

    @abstractmethod
    def run(self, **kwargs) -> str:
        """Execute the tool and return a string result."""
        ...

    def schema(self) -> dict:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.parameters,
            },
        }
