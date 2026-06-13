import litellm
from app.config import settings

litellm.drop_params = True  # tolerate provider param differences


class ModelRouter:
    """Single entry point for all LLM calls. Swap providers without touching callers."""

    def __init__(self) -> None:
        self.local_model = settings.local_model_name
        self.heavy_model = settings.heavy_model_name

    def _resolve(self, heavy: bool) -> dict:
        if heavy:
            return {
                "model": self.heavy_model,
                "api_key": settings.openrouter_api_key,
            }
        return {
            "model": self.local_model,
            "api_base": settings.local_model_base_url,
            "api_key": "not-needed",
        }

    async def complete(
        self,
        messages: list[dict],
        heavy: bool = False,
        tools: list[dict] | None = None,
    ):
        """Route a chat completion. `heavy=True` sends it to OpenRouter."""
        kwargs = self._resolve(heavy)
        if tools:
            kwargs["tools"] = tools
            kwargs["tool_choice"] = "auto"
        response = await litellm.acompletion(messages=messages, **kwargs)
        return response


router = ModelRouter()
