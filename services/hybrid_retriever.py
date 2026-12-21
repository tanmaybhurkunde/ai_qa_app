# Retrieve documents using semantic search. --> # Retrieve documents using BM25.--># Combine their rankings using RRF.--> # Return the highest-ranked documents.


from services.retriever import (
    get_relevant_documents,
    get_vector_store
)
from services.keyword_retriever import get_keyword_retriever


def get_hybrid_results(
    question,
    top_k=3,
    rrf_constant=60,
    threshold=0.8
):
    # 1. Semantic retrieval
    semantic_results = get_relevant_documents(
        question,
        threshold=threshold
    )

    # 2. BM25 retrieval
    keyword_retriever = get_keyword_retriever()
    keyword_results = keyword_retriever.invoke(question)

    # 3. Combine rankings using RRF
    scores = {}
    documents = {}

    for result_list in [semantic_results, keyword_results]:
        for rank, document in enumerate(result_list, start=1):
            content = document.page_content

            if content not in scores:
                scores[content] = 0
                documents[content] = document

            scores[content] += 1 / (rrf_constant + rank)

    # 4. Return top-ranked documents
    ranked_contents = sorted(
        scores,
        key=lambda content: scores[content],
        reverse=True
    )

    results = []

    for content in ranked_contents[:top_k]:
        results.append(
            (documents[content], scores[content])
        )

    return results


if __name__ == "__main__":
    question = "How does a Kafka producer decide which partition receives a message?"

    print("\n========== SEMANTIC SEARCH ==========")
    semantic_results = get_relevant_documents(
        question,
        threshold=0.8
    )

    for document in semantic_results:
        print(document.page_content[:500], "\n")

    print("\n========== BM25 SEARCH ==========")
    keyword_retriever = get_keyword_retriever()
    keyword_results = keyword_retriever.invoke(question)

    for document in keyword_results[:3]:
        print(document.page_content[:500], "\n")
