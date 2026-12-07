from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from services.llm_service import get_llm
from services.retriever import get_retriever


llm = get_llm()
retriever = get_retriever()


rag_prompt = ChatPromptTemplate.from_template(
    """
    You are a helpful data engineering assistant.

    Answer the question using only the provided context.

    If the answer is not available in the context,
    say that you don't have enough information.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
)


def format_docs(documents):
    return "\n\n".join(
        document.page_content for document in documents
    )


def retrieve_context(question):
    documents = retriever.invoke(question)
    return format_docs(documents)


rag_chain = (
    {
        "context": retrieve_context,
        "question": lambda question: question
    }
    | rag_prompt
    | llm
    | StrOutputParser()
)