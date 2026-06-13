import numpy as np
from app.vector_db import load_faiss_index
from app.reranker import rerank


def retrieve(query, k=10, use_reranker=True):
    """
    FAISS + optional reranking retriever (production RAG)
    """

    # Load FAISS + metadata
    index, data = load_faiss_index()

    chunks = data["chunks"]
    embedder = data["embedder"]

    # Step 1: Embed query
    query_vector = embedder.encode([query])

    # Step 2: FAISS search (get more for reranking)
    scores, indices = index.search(np.array(query_vector), k)

    raw_results = []

    for i, idx in enumerate(indices[0]):
        if idx == -1:
            continue

        raw_results.append({
            "content": chunks[idx]["chunks"] if "chunks" in chunks[idx] else chunks[idx]["content"],
            "metadata": chunks[idx]["metadata"],
            "score": float(scores[0][i])
        })

    # Step 3: OPTIONAL reranking (IMPORTANT upgrade)
    if use_reranker:
        try:
            results = rerank(query, raw_results, top_k=5)
        except Exception:
            # fallback if reranker fails
            results = raw_results[:5]
    else:
        results = raw_results[:5]

    return results