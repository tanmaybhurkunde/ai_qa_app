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

    # 1. Semantic retrieval with relevance threshold
    semantic_results = get_relevant_documents(
        question,
        threshold=threshold
    )

    # 2. Keyword retrieval
    keyword_retriever = get_keyword_retriever()
    keyword_results = keyword_retriever.invoke(question)

    # 3. Combine results using RRF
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

    # 4. Rank documents
    ranked_contents = sorted(
        scores,
        key=lambda content: scores[content],
        reverse=True
    )

    
    # 5. Calculate distances against the original question
    vector_store = get_vector_store()

    all_documents = vector_store.similarity_search_with_score(
        question,
        k=vector_store._collection.count()
    )

    distance_by_content = {}

    for document, distance in all_documents:
        distance_by_content[document.page_content] = distance

    # 6. Filter and return relevant documents
    results = []

    for content in ranked_contents:

        distance = distance_by_content.get(content)

        if distance is None:
            continue

        if distance <= threshold:
            results.append(
                (documents[content], scores[content])
            )

        if len(results) >= top_k:
            break

    return results



if __name__ == "__main__":

    questions = [
        "How does Kafka distribute data across brokers?",
        "What is machine learning?"
    ]

    for question in questions:

        print("\nQuestion:", question)

        results = get_hybrid_results(question)

        for index, (document, score) in enumerate(results):
            print("\nResult:", index + 1)
            print("Content:", document.page_content)
            print("RRF Score:", score)

        if not results:
            print("No sufficiently relevant documents found.")




















































# from services.retriever import get_relevant_documents
# from services.keyword_retriever import get_keyword_retriever


# def get_hybrid_results(question, top_k=3, rrf_constant=60):

#     # 1. Retrieve using semantic search
#     semantic_results = get_relevant_documents(question)

#     # 2. Retrieve using BM25
#     keyword_retriever = get_keyword_retriever()
#     keyword_results = keyword_retriever.invoke(question)

#     # 3. Store combined RRF scores
#     scores = {}
#     documents = {}

#     retrieval_results = [
#         semantic_results,
#         keyword_results
#     ]

#     for result_list in retrieval_results:
#         for rank, document in enumerate(result_list, start=1):

#             content = document.page_content

#             rrf_score = 1 / (rrf_constant + rank)

#             if content not in scores:
#                 scores[content] = 0
#                 documents[content] = document

#             scores[content] += rrf_score

#     # 4. Sort documents by combined RRF score
#     ranked_contents = sorted(
#         scores,
#         key=lambda content: scores[content],
#         reverse=True
#     )

#     # 5. Return top K documents with their scores
#     results = []

#     for content in ranked_contents[:top_k]:
#         results.append(
#             (documents[content], scores[content])
#         )

#     return results


# if __name__ == "__main__":

#     question = "How does Kafka distribute data across brokers?"

#     results = get_hybrid_results(question)

#     for index, (document, score) in enumerate(results):
#         print(f"\nResult {index + 1}:")
#         print("Content:", document.page_content)
#         print("RRF Score:", score)
