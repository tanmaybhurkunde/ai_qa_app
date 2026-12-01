from langchain_core.prompts import ChatPromptTemplate

qa_prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful AI assistant.
    User Question:
    {question}

    Provide a clear and concise answer. 
"""
)