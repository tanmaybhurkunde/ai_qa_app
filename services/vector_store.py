from langchain_chroma import Chroma
from services.embedding_service import embeddings
from loaders.document_loader import documents
from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=150,
    chunk_overlap=30
)

chunks = text_splitter.split_documents(documents)

vector_store = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    collection_name="kafka_docs",
    persist_directory="./chroma_db"
)

print("Chunks stored:", vector_store._collection.count())