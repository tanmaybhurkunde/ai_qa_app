from langchain_text_splitters import RecursiveCharacterTextSplitter
from loaders.document_loader import documents

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=30
)

chunks = text_splitter.split_documents(documents)

for index, chunk in enumerate(chunks):
    print(f"\nChunk {index + 1}:")
    print(chunk.page_content)
    print("Metadata:", chunk.metadata)
