
from typing import TypedDict
from langgraph.graph import StateGraph, START, END


# 1. Define shared state
class WorkflowState(TypedDict):
    number: int
    result: int


# 2. Define first node
def add_five(state: WorkflowState):
    result = state["number"] + 5

    return {
        "result": result
    }


# 3. Define second node
def multiply_by_two(state: WorkflowState):
    result = state["result"] * 2

    return {
        "result": result
    }


# 4. Create graph
graph_builder = StateGraph(WorkflowState)


# 5. Register nodes
graph_builder.add_node("add", add_five)
graph_builder.add_node("multiply", multiply_by_two)


# 6. Connect nodes
graph_builder.add_edge(START, "add")
graph_builder.add_edge("add", "multiply")
graph_builder.add_edge("multiply", END)


# 7. Compile graph
workflow = graph_builder.compile()


# 8. Execute graph
result = workflow.invoke({
    "number": 10,
    "result": 0
})

print(result)
