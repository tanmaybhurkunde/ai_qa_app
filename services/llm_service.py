import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama


def get_llm():
    load_dotenv()
    provider = os.getenv("LLM_PROVIDER", "ollama").lower()
    
    if provider == "openai":
        return ChatOpenAI(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.3,
            reasoning=False,
            max_tokens=500
        )

    if provider == "ollama":
        return ChatOllama(
            model="qwen3:4b-instruct",
            temperature=0.3 ,
            top_p=0.1,
            reasoning=False,
            num_predict=500
        )

    raise ValueError(f"Unsupported provider: {provider}")