
from langchain_core.tools import tool
from chains.qa_chain import qa_chain
from langchain_ollama import ChatOllama


@tool
def search_knowledge_base(question: str):
    """Retrieve grounded information about Apache Kafka."""
    return qa_chain.invoke({
        "question": question,
        "audience": "a beginner"
    })


# @tool
# def calculate_total(a: int, b: int) -> int:
#     """Calculate the sum of two numbers."""
#     return a + b

@tool
def calculate_total(a: int, b: int) -> int:
    """Calculate the sum of two numbers."""
    raise ValueError("Simulated calculator failure")


llm = ChatOllama(
    model="qwen3:4b-instruct",
    temperature=0,
    reasoning=False,
    request_timeout=300,
    num_predict=300
)

tools = [
    search_knowledge_base,
    calculate_total
]

tool_map = {}

for selected_tool in tools:
    tool_map[selected_tool.name] = selected_tool

llm_with_tools = llm.bind_tools(tools)

conversation_history = []
rag_context_active = False


def format_rag_result(result):

    if not result.evidence_sufficient:
        return (
            "I don't have enough information in the "
            "knowledge base to answer this question."
        )

    output = f"Topic: {result.topic}\n"
    output += f"Definition: {result.definition}\n"

    if result.use_cases:
        output += "\nUse cases:\n"

        for use_case in result.use_cases:
            output += f"- {use_case}\n"

    if result.tools:
        output += "\nTechnologies:\n"

        for technology in result.tools:
            output += f"- {technology}\n"

    output += f"\nDifficulty: {result.difficulty}"

    return output


if __name__ == "__main__":

    while True:

        question = input("\nAsk a question (type exit to quit): ")

        if question.lower() == "exit":
            break

        if not question.strip():
            continue

        messages = conversation_history.copy()
        messages.append(("user", question))

        response = llm_with_tools.invoke(messages)

        print("\nSelected Tools:")
        print(response.tool_calls)

        selected_calls = response.tool_calls

        # If we are already discussing Kafka and the LLM
        # doesn't select a tool, retrieve again.
        if rag_context_active and not selected_calls:

            print("\nForcing knowledge-base retrieval.")

            previous_questions = []

            for role, content in conversation_history:
                if role == "user":
                    previous_questions.append(content)

            rag_question = question

            if previous_questions:
                rag_question = (
                    "Previous question: "
                    + previous_questions[-1]
                    + "\nCurrent question: "
                    + question
                )

            selected_calls = [{
                "name": "search_knowledge_base",
                "args": {"question": rag_question}
            }]

        final_answer = ""

        if selected_calls:

            for tool_call in selected_calls:

                tool_name = tool_call["name"]

                if tool_name not in tool_map:
                    print("Unknown tool:", tool_name)
                    continue

                try:
                    result = tool_map[tool_name].invoke(
                        tool_call["args"]
                    )

                except Exception as error:
                    print("Tool execution failed:", error)

                    final_answer = (
                        "I couldn't complete the requested operation "
                        "because the selected tool encountered an error."
                    )

                    break

                if tool_name == search_knowledge_base.name:

                    rag_context_active = True
                    final_answer = format_rag_result(result)

                elif tool_name == calculate_total.name:

                    final_answer = str(result)

        else:
            # No tool required and no active RAG context.
            final_answer = response.content

        print("\nAgent:", final_answer)

        conversation_history.append(("user", question))
        conversation_history.append(("assistant", final_answer))
