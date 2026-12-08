
from langchain_community.retrievers import BM25Retriever

from loaders.document_loader import load_documents
from loaders.text_splitter import split_documents


def get_keyword_retriever():
    documents = load_documents()
    chunks = split_documents(documents)

    retriever = BM25Retriever.from_documents(
        chunks,
        k=3
    )

    return retriever


if __name__ == "__main__":
    retriever = get_keyword_retriever()

    question = "How does Kafka distribute data across brokers?"

    results = retriever.invoke(question)

    for index, document in enumerate(results):
        print(f"\nResult {index + 1}:")
        print("Content:", document.page_content)
































# from langchain_community.retrievers import BM25Retriever
# from loaders.document_loader import load_documents
# from loaders.text_splitter import split_documents


# def get_keyword_retriever():
#     documents = load_documents()
#     chunks = split_documents(documents)

#     retriever = BM25Retriever.from_documents(
#         chunks,
#         k=3
#     )

#     return retriever


# if __name__ == "__main__":
#     retriever = get_keyword_retriever()

#     question = "How does Kafka distribute data across brokers?"

#     results = retriever.invoke(question)

#     for index, document in enumerate(results):
#         print(f"\nResult {index + 1}:")
#         print("Content:", document.page_content)
#         print("Metadata:", document.metadata)