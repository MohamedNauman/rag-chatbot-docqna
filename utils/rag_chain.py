from langchain.chains import RetrievalQA
from langchain_ollama import OllamaLLM

def build_qa_chain(vectordb):
    llm = OllamaLLM(model="gemma:2b", temperature=0.2)
    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectordb.as_retriever(),
        return_source_documents=True
    )
