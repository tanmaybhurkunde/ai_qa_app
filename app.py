from chains.qa_chain import qa_chain

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    answer = qa_chain.invoke(
        {"question": question}
    )

    print("\nAnswer:")
    print(answer)
    print()