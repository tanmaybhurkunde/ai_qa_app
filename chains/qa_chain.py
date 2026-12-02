from services.llm_service import get_llm
from prompts.qa_prompt import qa_prompt
from schemas.topic_schema import TopicExplanation

# Now:
# Prompt → LLM with structured output → TopicExplanation object

llm = get_llm()

structured_llm = llm.with_structured_output(TopicExplanation)

qa_chain = (
    qa_prompt
    | structured_llm
)



# Previously:
# Prompt → LLM → StrOutputParser → String
# qa_chain = (
#     qa_prompt
#     | llm
#     | StrOutputParser()
# )