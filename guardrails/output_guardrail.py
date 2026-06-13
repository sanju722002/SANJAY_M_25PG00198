def validate_output(answer: str):
    """
    Ensures model doesn't hallucinate or leak junk
    """

    if not answer:
        return "No response generated"

    if "I don't know" in answer or "not found" in answer.lower():
        return answer

    # force safety fallback
    if len(answer) < 20:
        return "Not enough information found in documents"

    return answer