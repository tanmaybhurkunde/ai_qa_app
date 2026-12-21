
from datetime import datetime

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import ToolMessage


# @tool
# def calculate_total(a: int, b: int) -> int:
#     """Calculate the sum of two numbers."""
#     return a + b

@tool
def calculate_total(a: int, b: int) -> int:
    """Calculate the sum of two numbers."""

    if a < 0:
        raise ValueError("Negative numbers are not allowed.")

    return a + b


@tool
def get_current_date() -> str:
    """Get the current date."""
    return datetime.now().strftime("%Y-%m-%d")


@tool
def get_word_count(text: str) -> int:
    """Count the number of words in the given text."""
    return len(text.split())


# Register tools
tools = [
    calculate_total,
    get_current_date,
    get_word_count
]

tool_map = {
    selected_tool.name: selected_tool
    for selected_tool in tools
}


# Initialize LLM
llm = ChatOllama(
    model="qwen3:4b",
    temperature=0,
    # num_predict=150,
    reasoning=False,
    request_timeout=300
)

llm_with_tools = llm.bind_tools(tools)


def run_agent(question):

    messages = [
        (
            "user",
            "Complete this task using the available tools. "
            "Start by identifying and calling the first required tool. "
            "Do not calculate results yourself: " + question
        )
    ]

    max_iterations = 5
    iteration = 0

    while iteration < max_iterations:

        iteration += 1
        print(f"\nAgent iteration: {iteration}")

        response = llm_with_tools.invoke(messages)

        print("Tool calls:", response.tool_calls)

        messages.append(response)

        # No tool call means the agent is ready to respond
        if not response.tool_calls:
            print("\nFinal answer:", response.content)
            return

        # Execute each requested tool
        for tool_call in response.tool_calls:

            tool_name = tool_call["name"]
            tool_args = tool_call["args"]

            if tool_name not in tool_map:
                print("Unknown tool:", tool_name)
                return

            
            selected_tool = tool_map[tool_name]

            print("Selected tool:", tool_name)
            print("Arguments:", tool_args)

            try:
                result = selected_tool.invoke(tool_args)
                tool_output = str(result)

                print("Result:", result)

            except Exception as error:
                tool_output = f"Tool execution failed: {str(error)}"
                print("Error:", tool_output)
                return 

            messages.append(
                ToolMessage(
                    content=tool_output,
                    tool_call_id=tool_call["id"]
                )
            )

        # Ask the model to continue after receiving tool results
        messages.append(
            (
                "user",
                "Continue completing the original task. "
                "Use another tool if required. "
                "If all operations are complete, provide the final answer."
            )
        )

    print("\nMaximum iterations reached.")


# if __name__ == "__main__":

#     question = (
#         "Calculate -5 + 10 using calculate_total."
#     )

#     run_agent(question)


if __name__ == "__main__":

    try:
        result = calculate_total.invoke({
            "a": "hello",
            "b": 10
        })

        print("Result:", result)

    except Exception as error:
        print("Validation error:", error)










# if __name__ == "__main__":

#     response = llm_with_tools.invoke(
#         "Call get_word_count with this exact text: "
#         "Apache Kafka is a distributed event streaming platform."
#     )

#     print("Tool calls:", response.tool_calls)
#     print("LLM content:", response.content)
