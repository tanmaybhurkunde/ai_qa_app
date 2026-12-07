from chains.rag_chain import rag_chain

question = "How does Kafka distribute data across brokers?"

answer = rag_chain.invoke(question)

print("\nAnswer:")
print(answer)