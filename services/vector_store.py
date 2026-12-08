from langchain_chroma import Chroma

from loaders.document_loader import load_documents
from loaders.text_splitter import split_documents
from services.embedding_service import get_embeddings


def create_vector_store():
    documents = load_documents()
    chunks = split_documents(documents)
    for chunk in chunks:
        chunk.metadata["technology"] = "Kafka"
        chunk.metadata["category"] = "Streaming"

    embeddings = get_embeddings()


    # Remove the previous collection before rebuilding it.
    existing_store = Chroma(
        collection_name="kafka_docs",
        embedding_function=embeddings,
        persist_directory="./chroma_db"
    )

    existing_store.delete_collection()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="kafka_docs",
        persist_directory="./chroma_db"
    )
    results = vector_store.get(
    include=["metadatas", "documents"]
    )

    for metadata in results["metadatas"]:
        print(metadata)

    return vector_store


if __name__ == "__main__":
    vector_store = create_vector_store()

    print("Chunks stored:", vector_store._collection.count())