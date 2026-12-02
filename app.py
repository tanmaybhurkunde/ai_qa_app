from chains.qa_chain import qa_chain
from pydantic import ValidationError

while True:
    question = input("Ask a question: ")

    if question.lower() == "exit":
        break

    try:
        answer = qa_chain.invoke({
            "question": question,
            "audience": "a beginner"
        })

        print("\nTopic:", answer.topic)
        print("\nDefinition:", answer.definition)

        print("\nUse Cases:")
        for use_case in answer.use_cases:
            print("-", use_case)

    except ValidationError as error:
        print("\nInvalid structured output:")
        print(error)

    except Exception as error:
        print("\nSomething went wrong:")
        print(error)

    print()




# from chains.qa_chain import qa_chain

# while True:
#     question = input("Ask a question: ")

#     if question.lower() == "exit":
#         break

#     # print("\nAnswer:")

#     # for chunk in qa_chain.invoke(
#     #     {"question": question ,
#     #      "audience": "an experienced data engineer"}
#     # ):
#     #     print(chunk, end="", flush=True)

#     # print("\n")


#     # Using  the  Invoke
#     answer = qa_chain.invoke(
#         {"question": question ,
#         "audience": "an experienced data engineer"}
#     )

#     print("\nTopic:", answer.topic)
#     print("\nDefinition:", answer.definition)

#     print("\nUse Cases:")
#     for use_case in answer.use_cases:
#         print("-", use_case)