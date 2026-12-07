from langchain_chroma import Chroma

from services.embedding_service import get_embeddings

# get_retriever() creates and returns a retriever ;  
def get_retriever():
    embeddings = get_embeddings()

    vector_store = Chroma(
        collection_name="kafka_docs",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

    retriever = vector_store.as_retriever(
        search_kwargs={"k": 2}
    )

    return retriever

# if __name__ == "__main__" block runs only when you execute this file directly.
if __name__ == "__main__":
    retriever = get_retriever()

    results = retriever.invoke(
        "How does Kafka distribute data across brokers?"
    )

    for index, result in enumerate(results):
        print(f"\nResult {index + 1}:")
        print(result.page_content)





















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
