
from langchain_community.document_loaders import PyPDFLoader
from config.settings import PDF_PATH  # Import the variable

def load_pdf(path: str):
    loader = PyPDFLoader(PDF_PATH)
    return loader.load()

