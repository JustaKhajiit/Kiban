import json

from fastapi import APIRouter
from pydantic import BaseModel

from app.core.router import router as model_router
from app.core.plugin_loader import registry
from app.core.memory import memory

router = APIRouter(prefix="/api/chat", tags=["chat"])


class ChatRequest(BaseModel):
    messages: list[dict]
    heavy: bool = False
    use_tools: bool = True


@router.post("")
async def chat(req: ChatRequest):
    # 1. Retrieve relevant context from memory using the last user message.
    last_user = next(
        (m["content"] for m in reversed(req.messages) if m["role"] == "user"), ""
    )
    context = memory.query(last_user) if last_user else []
    messages = list(req.messages)
    if context:
        messages.insert(
            0,
            {
                "role": "system",
                "content": "Relevant context:\n" + "\n".join(context),
            },
        )

    # 2. First model call (with tools if enabled).
    tools = registry.schemas() if req.use_tools else None
    response = await model_router.complete(messages, heavy=req.heavy, tools=tools)
    msg = response.choices[0].message

    # 3. If the model requested a tool, execute it and call again.
    if getattr(msg, "tool_calls", None):
        messages.append(msg.model_dump())
        for call in msg.tool_calls:
            tool = registry.get(call.function.name)
            args = json.loads(call.function.arguments or "{}")
            result = tool.run(**args) if tool else f"Unknown tool {call.function.name}"
            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": call.id,
                    "content": str(result),
                }
            )
        response = await model_router.complete(messages, heavy=req.heavy)
        msg = response.choices[0].message

    return {"reply": msg.content}