# make positive and negative queries report separately.

from services.hybrid_retriever import get_hybrid_results
from evaluation.evaluation_dataset import evaluation_dataset


def evaluate_retrieval(top_k=3):

    total_precision = 0
    total_recall = 0
    evaluated_questions = 0

    negative_queries = 0
    false_retrievals = 0

    for item in evaluation_dataset:

        question = item["question"]
        expected_contexts = item["expected_contexts"]

        results = get_hybrid_results(
            question,
            top_k=top_k
        )

        retrieved_contents = [
            document.page_content
            for document, score in results
        ]

        print("\nQuestion:", question)

        # Negative-query evaluation
        if not expected_contexts:

            negative_queries += 1

            if retrieved_contents:
                false_retrievals += 1
                print("Status: False retrieval")
            else:
                print("Status: Correct abstention")

            continue

        # Identify relevant retrieved documents
        relevant_count = 0

        for expected_context in expected_contexts:

            for content in retrieved_contents:

                if expected_context in content:
                    relevant_count += 1
                    break

        # Context Precision
        context_precision = (
            relevant_count / len(retrieved_contents)
            if retrieved_contents else 0
        )

        # Context Recall
        context_recall = (
            relevant_count / len(expected_contexts)
        )

        total_precision += context_precision
        total_recall += context_recall
        evaluated_questions += 1

        print("Relevant contexts:", relevant_count)
        print("Context Precision:", context_precision)
        print("Context Recall:", context_recall)

    print("\n========== FINAL RESULTS ==========")

    if evaluated_questions > 0:

        print(
            "Average Context Precision:",
            total_precision / evaluated_questions
        )

        print(
            "Average Context Recall:",
            total_recall / evaluated_questions
        )

    print("Negative queries:", negative_queries)
    print("False retrievals:", false_retrievals)

    if negative_queries > 0:

        false_retrieval_rate = (
            false_retrievals / negative_queries
        )

        print(
            "False Retrieval Rate:",
            false_retrieval_rate
        )


if __name__ == "__main__":
    evaluate_retrieval()





































# from services.hybrid_retriever import get_hybrid_results
# from evaluation.evaluation_dataset import evaluation_dataset

# # Implement Precision@K and Recall@K
# def evaluate_retrieval(top_k=3):

#     total_precision = 0
#     total_recall = 0
#     evaluated_questions = 0

#     for item in evaluation_dataset:

#         question = item["question"]
#         expected_context = item["expected_context"]

#         results = get_hybrid_results(
#             question,
#             top_k=top_k
#         )

#         # Skip questions without an expected relevant passage.
#         if expected_context is None:
#             print("\nQuestion:", question)
#             print("Expected: No relevant document")

#         if results:
#             print("Status: False retrieval")
#             print("Retrieved documents:", len(results))
#         else:
#             print("Status: Correct abstention")

#         continue

#         relevant_count = 0

#         for document, score in results:
#             if expected_context in document.page_content:
#                 relevant_count += 1

#         precision = relevant_count / top_k
#         recall = relevant_count / 1

#         total_precision += precision
#         total_recall += recall
#         evaluated_questions += 1

#         print("\nQuestion:", question)
#         print("Relevant documents:", relevant_count)
#         print("Precision@K:", precision)
#         print("Recall@K:", recall)

#     if evaluated_questions > 0:
#         print("\n========== FINAL RESULTS ==========")
#         print("Average Precision@K:",
#               total_precision / evaluated_questions)
#         print("Average Recall@K:",
#               total_recall / evaluated_questions)


# if __name__ == "__main__":
#     evaluate_retrieval()
