from sentence_transformers import SentenceTransformer

class Embedder:
    def __init__(self, model_name):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts):
        return self.model.encode(
            [f"passage: {t}" for t in texts],
            normalize_embeddings=True, convert_to_numpy=True,
            show_progress_bar=False,
        )

    def embed_query(self, text):
        return self.model.encode(
            [f"query: {text}"], normalize_embeddings=True,
            convert_to_numpy=True, show_progress_bar=False,
        )
