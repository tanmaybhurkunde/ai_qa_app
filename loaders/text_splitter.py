
from langchain_text_splitters import RecursiveCharacterTextSplitter
from loaders.document_loader import load_documents

# Document loading is reusable   -----  Chunking is reusable.
def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120
    )

    chunks = text_splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":
    documents = load_documents()
    chunks = split_documents(documents)

    for index, chunk in enumerate(chunks):
        print(f"\nChunk {index + 1}:")
        print(chunk.page_content)
        print("Metadata:", chunk.metadata)
