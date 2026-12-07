
from loaders.document_loader import load_documents
from loaders.text_splitter import split_documents
from services.embedding_service import get_embeddings


# reusable functions for all three operations


def generate_document_embeddings():
    documents = load_documents()
    chunks = split_documents(documents)

    embeddings = get_embeddings()

    vectors = embeddings.embed_documents(
        [chunk.page_content for chunk in chunks]
    )

    return chunks, vectors


if __name__ == "__main__":
    chunks, vectors = generate_document_embeddings()

    print("Number of chunks:", len(chunks))
    print("Number of embeddings:", len(vectors))
    print("Dimensions per embedding:", len(vectors[0]))
