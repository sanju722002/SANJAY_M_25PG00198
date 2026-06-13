from flashrank import Ranker

ranker = Ranker()

class RerankRequest:
    def __init__(self, query, passages):
        self.query = query
        self.passages = passages


def rerank(query, results, top_k=5):

    passages = []

    for i, r in enumerate(results):
        passages.append({
            "id": str(i),
            "text": r["content"]
        })

    # ✅ IMPORTANT: MUST BE OBJECT (NOT dict)
    request = RerankRequest(query, passages)

    ranked = ranker.rerank(request)

    reranked_results = []

    for item in ranked[:top_k]:
        idx = int(item["id"])
        reranked_results.append(results[idx])

    return reranked_results