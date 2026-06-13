def fallback_response(retrieved_chunks):
    """
    Fallback response when LLM/API fails.
    Shows retrieved document chunks instead of crashing.
    """

    chunk_text = "\n\n".join(
        [chunk["content"][:500] for chunk in retrieved_chunks]
    )

    return {
        "answer": (
            "⚠️ AI generation is currently unavailable.\n\n"
            "Showing retrieved document content:\n\n"
            f"{chunk_text}"
        ),
        "sources": retrieved_chunks
    }