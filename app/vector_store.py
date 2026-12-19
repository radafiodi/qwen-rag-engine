import json
from pathlib import Path
import faiss
import numpy as np

class VectorStore:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.index_path = self.directory / "vectors.faiss"
        self.meta_path = self.directory / "metadata.json"
        self.index = None
        self.metadata = []
        if self.index_path.exists() and self.meta_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            self.metadata = json.loads(self.meta_path.read_text(encoding="utf-8"))

    def add(self, vectors, records):
        vectors = np.asarray(vectors, dtype="float32")
        if vectors.ndim != 2 or len(vectors) != len(records):
            raise ValueError("Vectors and metadata lengths must match")
        if not len(vectors):
            return
        if self.index is None:
            self.index = faiss.IndexFlatIP(vectors.shape[1])
        elif self.index.d != vectors.shape[1]:
            raise ValueError("Embedding dimension mismatch")
        self.index.add(vectors)
        self.metadata.extend(records)
        self.save()

    def search(self, vector, top_k=5):
        if self.index is None or self.index.ntotal == 0:
            return []
        scores, ids = self.index.search(np.asarray(vector, dtype="float32"),
                                        min(top_k, self.index.ntotal))
        found = []
        for score, idx in zip(scores[0], ids[0]):
            if idx >= 0:
                row = dict(self.metadata[idx])
                row["score"] = float(score)
                found.append(row)
        return found

    def save(self):
        if self.index is not None:
            faiss.write_index(self.index, str(self.index_path))
        self.meta_path.write_text(json.dumps(self.metadata, ensure_ascii=False, indent=2),
                                  encoding="utf-8")
