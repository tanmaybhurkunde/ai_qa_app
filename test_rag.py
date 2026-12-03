from chains.rag_chain import rag_chain

question = "Who created Apache Kafka?"

answer = rag_chain.invoke(question)

print("\nAnswer:")
print(answer)