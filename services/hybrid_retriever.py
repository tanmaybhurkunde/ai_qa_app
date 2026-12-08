# Retrieve documents using semantic search. --> # Retrieve documents using BM25.--># Combine their rankings using RRF.--> # Return the highest-ranked documents.


from services.retriever import get_relevant_documents
from services.keyword_retriever import get_keyword_retriever


def get_hybrid_results(question, top_k=3, rrf_constant=60):

    # 1. Retrieve using semantic search
    semantic_results = get_relevant_documents(question)

    # 2. Retrieve using BM25
    keyword_retriever = get_keyword_retriever()
    keyword_results = keyword_retriever.invoke(question)

    # 3. Store combined RRF scores
    scores = {}
    documents = {}

    retrieval_results = [
        semantic_results,
        keyword_results
    ]

    for result_list in retrieval_results:
        for rank, document in enumerate(result_list, start=1):

            content = document.page_content

            rrf_score = 1 / (rrf_constant + rank)

            if content not in scores:
                scores[content] = 0
                documents[content] = document

            scores[content] += rrf_score

    # 4. Sort documents by combined RRF score
    ranked_contents = sorted(
        scores,
        key=lambda content: scores[content],
        reverse=True
    )

    # 5. Return top K documents with their scores
    results = []

    for content in ranked_contents[:top_k]:
        results.append(
            (documents[content], scores[content])
        )

    return results


if __name__ == "__main__":

    question = "How does Kafka distribute data across brokers?"

    results = get_hybrid_results(question)

    for index, (document, score) in enumerate(results):
        print(f"\nResult {index + 1}:")
        print("Content:", document.page_content)
        print("RRF Score:", score)
