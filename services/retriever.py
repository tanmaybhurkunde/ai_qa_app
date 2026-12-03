from langchain_chroma import Chroma
from services.embedding_service import embeddings

vector_store = Chroma(
    collection_name="kafka_docs",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# retriever

retriever = vector_store.as_retriever(
    search_kwargs={"k": 2}
)

results = retriever.invoke(
    "How does Kafka distribute data across brokers?"
)

for index, document in enumerate(results):
    print(f"\nResult {index + 1}:")
    print(document.page_content)



# similarity_search()
# results = vector_store.similarity_search(
#     query="How does Kafka distribute data across brokers?",
#     k=2
# )

# for index, document in enumerate(results):
#     print(f"\nResult {index + 1}:")
#     print(document.page_content)
#     print("Metadata:", document.metadata)