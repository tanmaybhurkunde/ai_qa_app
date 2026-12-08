from langchain_chroma import Chroma

from services.embedding_service import get_embeddings

# initializes the existing Chroma collection
def get_vector_store():
    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="kafka_docs",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

    return vector_store

# retrieves and filters documents
def get_relevant_documents(question, threshold=0.8, k=3):
    vector_store = get_vector_store()

    results = vector_store.similarity_search_with_score(
    query=question,
    k=k,
    filter={
        "technology": "Kafka"
    }
    )

    relevant_documents = []

    for document, score in results:
        if score <= threshold:
            relevant_documents.append(document)

    return relevant_documents


if __name__ == "__main__":
    vector_store = get_vector_store()

    question = "How does Kafka distribute data across brokers?"

    documents = get_relevant_documents(question)

    for index, document in enumerate(documents):
        print(f"\nResult {index + 1}:")
        print("Content:", document.page_content)
        print("Metadata:", document.metadata)













    # questions = [
    #     "How does Kafka distribute data across brokers?",
    #     "What is machine learning?"
    # ]

    # for question in questions:
    #     print("\nQuestion:", question)

    #     results = vector_store.similarity_search_with_score(
    #         query=question,
    #         k=3
    #     )

    #     for index, (document, score) in enumerate(results):
    #         print(f"\nResult {index + 1}")
    #         print("Distance:", round(score, 3))
    #         print("Content:", document.page_content)










# if __name__ == "__main__":
#     question = "What is machine learning?"

#     documents = get_relevant_documents(question)

#     if documents:
#         for index, document in enumerate(documents):
#             print(f"\nResult {index + 1}:")
#             print(document.page_content)
#     else:
#         print("No sufficiently relevant documents found.")




















#  not having relevant threshold 
# if __name__ == "__main__" block runs only when you execute this file directly.
# if __name__ == "__main__":
#     embeddings = get_embeddings()

#     vector_store = Chroma(
#         collection_name="kafka_docs",
#         embedding_function=embeddings,
#         persist_directory="./chroma_db"
#     )

#     results = vector_store.similarity_search_with_score(
#         query="What is machine learning?",
#         k=3
#     )

#     for index, (document, score) in enumerate(results):
#         print(f"\nResult {index + 1}:")
#         print("Content:", document.page_content)
#         print("Distance:", score)





















# from langchain_chroma import Chroma

# from services.embedding_service import get_embeddings

# # retriever reusable  ; Chroma connects to your existing database
# def get_retriever():
#     embeddings = get_embeddings()

#     vector_store = Chroma(
#         collection_name="kafka_docs",
#         embedding_function=embeddings,
#         persist_directory="./chroma_db"
#     )

#     retriever = vector_store.as_retriever(
#         search_kwargs={"k": 2}
#     )

#     return retriever


# if __name__ == "__main__":
#     retriever = get_retriever()

#     results = retriever.invoke(
#         "How does Kafka distribute data across brokers?"
#     )

#     for index, document in enumerate(results):
#         print(f"\nResult {index + 1}:")
#         print(document.page_content)
