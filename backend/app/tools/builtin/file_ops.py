from pathlib import Path
from app.tools.base import BaseTool

# Define allowed root directories
ALLOWED_ROOTS = [
    Path("/code/plugins").resolve(), 
    Path("/frontend_src").resolve() # Matches the new mount point in docker-compose
]

def _safe_path(rel: str) -> Path:
    target = (Path("/") / rel).resolve()
    
    # Check if the target starts with any of the allowed roots
    is_safe = any(str(target).startswith(str(root)) for root in ALLOWED_ROOTS)
    
    if not is_safe:
        raise ValueError(f"Path {rel} escapes allowed sandbox areas")
    return target


class WriteFileTool(BaseTool):
    name = "write_file"
    description = "Write text content to a file inside the plugins sandbox."
    parameters = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Relative path under plugins/"},
            "content": {"type": "string", "description": "File contents"},
        },
        "required": ["path", "content"],
    }

    def run(self, path: str, content: str) -> str:
        target = _safe_path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        return f"Wrote {len(content)} bytes to plugins/{path}"


class ReadFileTool(BaseTool):
    name = "read_file"
    description = "Read a file from inside the plugins sandbox."
    parameters = {
        "type": "object",
        "properties": {
            "path": {"type": "string", "description": "Relative path under plugins/"},
        },
        "required": ["path"],
    }

    def run(self, path: str) -> str:
        target = _safe_path(path)
        if not target.exists():
            return f"File not found: plugins/{path}"
        return target.read_text(encoding="utf-8")