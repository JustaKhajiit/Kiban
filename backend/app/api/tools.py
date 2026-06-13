from fastapi import APIRouter
from app.core.plugin_loader import registry

router = APIRouter(prefix="/api/tools", tags=["tools"])


@router.get("")
def list_tools():
    return {"tools": registry.names(), "schemas": registry.schemas()}


@router.post("/reload")
def reload_tools():
    """Call after the AI writes a new tool to hot-register it."""
    registry.reload()
    return {"status": "reloaded", "tools": registry.names()}