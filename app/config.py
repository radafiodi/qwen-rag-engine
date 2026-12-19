from dataclasses import dataclass
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    llm_base_url: str = os.getenv("LLM_BASE_URL", "http://127.0.0.1:8080/v1")
    llm_api_key: str = os.getenv("LLM_API_KEY", "not-needed")
    llm_model: str = os.getenv("LLM_MODEL", "local-model")
    llm_timeout: float = float(os.getenv("LLM_TIMEOUT", "120"))
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "intfloat/multilingual-e5-base")
    data_dir: Path = Path(os.getenv("DATA_DIR", "data"))
    chunk_size: int = int(os.getenv("CHUNK_SIZE", "900"))
    chunk_overlap: int = int(os.getenv("CHUNK_OVERLAP", "150"))
    top_k: int = int(os.getenv("TOP_K", "5"))
    max_context_chars: int = int(os.getenv("MAX_CONTEXT_CHARS", "12000"))
    server_name: str = os.getenv("GRADIO_SERVER_NAME", "127.0.0.1")
    server_port: int = int(os.getenv("GRADIO_SERVER_PORT", "7860"))

    @property
    def index_dir(self):
        return self.data_dir / "index"

    @property
    def documents_dir(self):
        return self.data_dir / "documents"

settings = Settings()
