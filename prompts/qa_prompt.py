
from langchain_core.prompts import ChatPromptTemplate

qa_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a data engineering tutor.

        Generate a structured explanation of the requested topic.

        Follow these rules:
        - topic: Only the name of the technical concept.
        - definition: A concise explanation of the concept.
        - use_cases: A list of practical real-world applications.
        - Include at least 3 relevant use cases.
        - Do not put explanations inside the topic field.
        - tools: List relevant technologies associated with the topic.
        - difficulty: Classify the topic as Beginner, Intermediate, or Advanced.
        """
    ),
    (
        "human",
        "Explain {question} to {audience}.", 
    )
])



# from_template
# qa_prompt = ChatPromptTemplate.from_template(
#     """
#     You are a helpful AI assistant.
#     User Question:
#     {question}

#     Provide a clear and concise answer. 
# """
# )