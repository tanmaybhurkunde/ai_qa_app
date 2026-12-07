
from langchain_ollama import OllamaEmbeddings


def get_embeddings():
    return OllamaEmbeddings(
        model="nomic-embed-text"
    )


if __name__ == "__main__":
    embeddings = get_embeddings()

    text = "Apache Kafka is a distributed event streaming platform."

    vector = embeddings.embed_query(text)

    print("Embedding:")
    print(vector)

    print("\nVector dimensions:")
    print(len(vector))
