from services.retriever import get_vector_store

vector_store = get_vector_store()

questions = [
    "How does Kafka distribute data across brokers?",
    "What is machine learning?"
]

for question in questions:
    print("\nQuestion:", question)

    results = vector_store.similarity_search_with_score(
        question,
        k=3
    )

    for document, score in results:
        print("Distance:", score)
        print("Content:", document.page_content)