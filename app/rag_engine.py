from pathlib import Path
import shutil
from app.config import settings
from app.document_loader import load_document
from app.chunking import chunk_text
from app.embeddings import Embedder
from app.vector_store import VectorStore
from app.llm_client import LLMClient

class RAGEngine:
    def __init__(self):
        settings.data_dir.mkdir(parents=True, exist_ok=True)
        settings.documents_dir.mkdir(parents=True, exist_ok=True)
        self.embedder = Embedder(settings.embedding_model)
        self.store = VectorStore(settings.index_dir)
        self.llm = LLMClient()

    def ingest_file(self, file_path):
        source = Path(file_path)
        pages = load_document(source)
        texts, records = [], []
        for page in pages:
            for number, chunk in enumerate(
                chunk_text(page["text"], settings.chunk_size, settings.chunk_overlap), 1
            ):
                texts.append(chunk)
                records.append({"text": chunk, "source": page["source"],
                                "page": page["page"], "chunk": number})
        if not texts:
            return 0
        self.store.add(self.embedder.embed_documents(texts), records)
        destination = settings.documents_dir / source.name
        if source.resolve() != destination.resolve():
            shutil.copy2(source, destination)
        return len(texts)

    def ask(self, question):
        question = question.strip()
        if not question:
            return "Please enter a question.", ""
        hits = self.store.search(self.embedder.embed_query(question), settings.top_k)
        if not hits:
            return "No indexed excerpts found. Upload and index a document first.", ""
        excerpts, citations = [], []
        for i, hit in enumerate(hits, 1):
            page = f", page {hit['page']}" if hit.get("page") else ""
            label = f"[{i}] {hit['source']}{page}, chunk {hit['chunk']}"
            excerpts.append(f"{label}\\n{hit['text']}")
            citations.append(f"{label} (similarity: {hit['score']:.3f})")
        context = "\\n\\n".join(excerpts)[:settings.max_context_chars]
        return self.llm.answer(question, context), "\\n".join(citations)
