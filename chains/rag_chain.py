
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from services.llm_service import get_llm
from services.hybrid_retriever import get_hybrid_results

llm = get_llm()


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


def format_docs(results):
    return "\n\n".join(
        document.page_content
        for document, score in results
    )


def retrieve_context(question):
    results = get_hybrid_results(question)

    if not results:
        return "No sufficiently relevant information found."

    return format_docs(results)


rag_chain = (
    {
        "context": retrieve_context,
        "question": lambda question: question
    }
    | rag_prompt
    | llm
    | StrOutputParser()
)

































# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser

# from services.llm_service import get_llm
# # from services.retriever import get_retriever
# from services.retriever import get_relevant_documents

# llm = get_llm()
# # retriever = get_retriever()


# rag_prompt = ChatPromptTemplate.from_template(
#     """
#     You are a helpful data engineering assistant.

#     Answer the question using only the provided context.

#     If the answer is not available in the context,
#     say that you don't have enough information.

#     Context:
#     {context}

#     Question:
#     {question}

#     Answer:
#     """
# )


# def format_docs(documents):
#     return "\n\n".join(
#         document.page_content for document in documents
#     )


# def retrieve_context(question):
#     documents = get_relevant_documents(question)

#     if not documents:
#         return "No sufficiently relevant information found."

#     return format_docs(documents)


# rag_chain = (
#     {
#         "context": retrieve_context,
#         "question": lambda question: question
#     }
#     | rag_prompt
#     | llm
#     | StrOutputParser()
# )