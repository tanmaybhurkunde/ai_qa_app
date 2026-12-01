from langchain_core.output_parsers import StrOutputParser
from services.llm_service import get_llm
from prompts.qa_prompt import qa_prompt


llm = get_llm()

qa_chain = (
    qa_prompt
    | llm
    | StrOutputParser()
)