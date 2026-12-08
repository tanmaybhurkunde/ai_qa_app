
from chains.rag_chain import rag_chain
from services.hybrid_retriever import get_hybrid_results


def evaluate_answer(question):

    # Retrieve context
    results = get_hybrid_results(question)

    context = "\n\n".join(
        document.page_content
        for document, score in results
    )

    # Generate answer
    answer = rag_chain.invoke(question)

    print("\nQuestion:", question)
    print("\nRetrieved Context:", context)
    print("\nGenerated Answer:", answer)

    return context, answer


if __name__ == "__main__":

    question = "How does Kafka distribute data across brokers?"

    evaluate_answer(question)
