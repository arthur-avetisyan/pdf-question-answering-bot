
from langchain_google_genai import ChatGoogleGenerativeAI
from config.settings import LLM_MODEL

def get_llm():
    return ChatGoogleGenerativeAI(
        model=LLM_MODEL,
        temperature=0
    )

