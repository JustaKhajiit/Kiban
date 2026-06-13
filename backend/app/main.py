from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import chat, tools

app = FastAPI(title="Kiban", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat.router)
app.include_router(tools.router)


@app.get("/")
def health():
    return {"status": "ok", "service": "kiban-backend"}
