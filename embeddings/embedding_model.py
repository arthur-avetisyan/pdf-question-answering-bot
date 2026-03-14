
from langchain_google_genai import GoogleGenerativeAIEmbeddings

from config.settings import EMBEDDING_MODEL

def get_embedding_model():
    return GoogleGenerativeAIEmbeddings(
        model=EMBEDDING_MODEL
    )


