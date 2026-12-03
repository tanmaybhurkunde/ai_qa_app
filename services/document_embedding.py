
from langchain_ollama import OllamaEmbeddings
from loaders.document_loader import documents
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=30
)

chunks = text_splitter.split_documents(documents)

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

vectors = embeddings.embed_documents(
    [chunk.page_content for chunk in chunks]
)

print("Number of chunks:", len(chunks))
print("Number of embeddings:", len(vectors))
print("Dimensions per embedding:", len(vectors[0]))
