
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from services.llm_service import get_llm
from chains.rag_chain import rag_chain
from services.hybrid_retriever import get_hybrid_results


llm = get_llm()

faithfulness_prompt = ChatPromptTemplate.from_template(
    """
    Evaluate whether the answer is supported by the context.

    Context:
    {context}

    Answer:
    {answer}

    Give a score between 0 and 1.
    1 means fully supported.
    0 means completely unsupported.

    Return only the score and a short explanation.
    """
)

relevancy_prompt = ChatPromptTemplate.from_template(
    """
    Evaluate whether the answer addresses the question.

    Question:
    {question}

    Answer:
    {answer}

    Give a score between 0 and 1.
    1 means directly relevant.
    0 means completely irrelevant.

    Return only the score and a short explanation.
    """
)


def evaluate_answer(question):

    results = get_hybrid_results(question)

    context = "\n\n".join(
        document.page_content
        for document, score in results
    )

    answer = rag_chain.invoke(question)

    faithfulness_chain = (
        faithfulness_prompt
        | llm
        | StrOutputParser()
    )

    relevancy_chain = (
        relevancy_prompt
        | llm
        | StrOutputParser()
    )

    faithfulness = faithfulness_chain.invoke(
        {
            "context": context,
            "answer": answer
        }
    )

    relevancy = relevancy_chain.invoke(
        {
            "question": question,
            "answer": answer
        }
    )

    print("\nQuestion:", question)
    print("\nAnswer:", answer)
    print("\nFaithfulness:", faithfulness)
    print("\nAnswer Relevancy:", relevancy)


if __name__ == "__main__":

    question = "How does Kafka distribute data across brokers?"

    evaluate_answer(question)
