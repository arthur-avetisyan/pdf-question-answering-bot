
from dotenv import load_dotenv
load_dotenv()

from config.settings import PDF_PATH
from loaders.pdf_loader import load_pdf
from processing.text_splitter import get_text_chunks
from embeddings.embedding_model import get_embedding_model
from vectorstore.faiss_store import create_vectorstore
from retriever.retriever import get_retriever
from llm.llm_model import get_llm
from chains.qa_chain import build_qa_chain

def main():
    docs = load_pdf(PDF_PATH)
    chunks = get_text_chunks(docs)

    embeddings = get_embedding_model()
    vectorstore = create_vectorstore(chunks, embeddings)

    retriever = get_retriever(vectorstore)
    llm = get_llm()

    qa_chain = build_qa_chain(llm, retriever)

    while True:
        query = input("\nAsk a question (or 'exit'): ")
        if query.lower() == "exit":
            break

        response = qa_chain.invoke({"input": query})
        print("\nAnswer:", response["answer"])

if __name__ == "__main__":
    main()

