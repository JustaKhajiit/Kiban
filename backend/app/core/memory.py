import chromadb
from app.config import settings


class Memory:
    """Vector store for long-term context. Backed by the chromadb container."""

    def __init__(self, collection_name: str = "kiban_memory") -> None:
        self.client = chromadb.HttpClient(
            host=settings.chroma_host, port=settings.chroma_port
        )
        self.collection = self.client.get_or_create_collection(collection_name)

    def add(self, doc_id: str, text: str, metadata: dict | None = None) -> None:
        self.collection.add(
            ids=[doc_id], documents=[text], metadatas=[metadata or {}]
        )

    def query(self, text: str, n_results: int = 4) -> list[str]:
        res = self.collection.query(query_texts=[text], n_results=n_results)
        return res.get("documents", [[]])[0]


memory = Memory()
