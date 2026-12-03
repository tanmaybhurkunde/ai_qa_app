
from langchain_ollama import OllamaEmbeddings

embeddings = OllamaEmbeddings(
    model="nomic-embed-text"
)

text = "Apache Kafka is a distributed event streaming platform."

vector = embeddings.embed_query(text)

print("Embedding:")
print(vector)

print("\nVector dimensions:")
print(len(vector))
