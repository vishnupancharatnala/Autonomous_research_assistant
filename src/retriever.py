from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from src.utils.file_utils import property_file_reader

config = property_file_reader()
EMBEDDING_MODEL = config["ModelProperties"]["EMBEDDING_MODEL"]


class Retriever:
    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)
        self.index = None
        self.paper_texts = []

    def build_index(self, papers):
        self.paper_texts = [p["abstract"] for p in papers]
        embeddings = self.model.encode(self.paper_texts)

        dim = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dim)
        self.index.add(np.array(embeddings, dtype="float32"))

    def retrieve(self, query, top_k=5):
        query_vec = self.model.encode([query])
        _, indices = self.index.search(
            np.array(query_vec, dtype="float32"),
            top_k
        )
        return [self.paper_texts[i] for i in indices[0]]
