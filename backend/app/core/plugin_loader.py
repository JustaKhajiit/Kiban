import importlib
import inspect
import pkgutil

from app.tools.base import BaseTool


class ToolRegistry:
    """Discovers every BaseTool subclass under app.tools and registers it.

    Drop a new tool file into app/tools/ (or app/tools/builtin/) and call
    `reload()` — no core edits required. This is the self-expanding loop.
    """

    def __init__(self) -> None:
        self._tools: dict[str, BaseTool] = {}
        self.reload()

    def reload(self) -> None:
        self._tools.clear()
        import app.tools as tools_pkg

        for _, modname, _ in pkgutil.walk_packages(
            tools_pkg.__path__, prefix="app.tools."
        ):
            if modname.endswith(".base"):
                continue
            module = importlib.import_module(modname)
            importlib.reload(module)
            for _, obj in inspect.getmembers(module, inspect.isclass):
                if issubclass(obj, BaseTool) and obj is not BaseTool:
                    instance = obj()
                    self._tools[instance.name] = instance

    def schemas(self) -> list[dict]:
        """OpenAI-style tool schemas to hand to the model."""
        return [t.schema() for t in self._tools.values()]

    def get(self, name: str) -> BaseTool | None:
        return self._tools.get(name)

    def names(self) -> list[str]:
        return list(self._tools.keys())


registry = ToolRegistry()