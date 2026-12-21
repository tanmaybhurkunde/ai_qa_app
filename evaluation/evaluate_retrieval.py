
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

        # Identify relevant retrieved chunks
        relevant_chunks = set()

        for index, content in enumerate(retrieved_contents):

            for expected_context in expected_contexts:

                if expected_context in content:
                    relevant_chunks.add(index)
                    break

        # Identify successfully retrieved expected contexts
        matched_contexts = 0

        for expected_context in expected_contexts:

            for content in retrieved_contents:

                if expected_context in content:
                    matched_contexts += 1
                    break

        # Context Precision
        context_precision = 0

        if retrieved_contents:
            context_precision = (
                len(relevant_chunks) / len(retrieved_contents)
            )

        # Context Recall
        context_recall = (
            matched_contexts / len(expected_contexts)
        )

        total_precision += context_precision
        total_recall += context_recall
        evaluated_questions += 1

        print("Retrieved chunks:", len(retrieved_contents))
        print("Relevant chunks:", len(relevant_chunks))
        print("Matched expected contexts:", matched_contexts)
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
