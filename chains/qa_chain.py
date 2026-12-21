from services.llm_service import get_llm
from services.hybrid_retriever import get_hybrid_results

from prompts.qa_prompt import qa_prompt
from schemas.topic_schema import TopicExplanation


llm = get_llm()

structured_llm = llm.with_structured_output(TopicExplanation)


def retrieve_context(question):

    results = get_hybrid_results(question)

    if not results:
        return ""

    context = []

    for document, score in results:
        context.append(document.page_content)

    return "\n\n".join(context)


qa_chain = (
    {
        "context": lambda inputs: retrieve_context(inputs["question"]),
        "question": lambda inputs: inputs["question"],
        "audience": lambda inputs: inputs["audience"]
    }
    | qa_prompt
    | structured_llm
)