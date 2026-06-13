import faiss
import numpy as np
import pickle
from sentence_transformers import SentenceTransformer

MODEL_NAME = "all-MiniLM-L6-v2"


def build_faiss_index(chunks):
    """
    Build FAISS index + store metadata
    """

    embedder = SentenceTransformer(MODEL_NAME)

    texts = [chunk["content"] for chunk in chunks]

    embeddings = embedder.encode(texts, show_progress_bar=True)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    data = {
        "chunks": chunks,
        "embedder": embedder
    }

    # Save index
    faiss.write_index(index, "vector_store/faiss.index")

    # Save metadata
    with open("vector_store/chunks.pkl", "wb") as f:
        pickle.dump(data, f)

    return index, data


def load_faiss_index():
    """
    Load saved FAISS index + metadata
    """

    index = faiss.read_index("vector_store/faiss.index")

    with open("vector_store/chunks.pkl", "rb") as f:
        data = pickle.load(f)

    return index, data