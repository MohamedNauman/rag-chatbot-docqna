from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
def prepare_vector_store(text):
    splitter=RecursiveCharacterTextSplitter(chunk_size=500,chunk_overlap=100)
    documents=splitter.create_documents([text])
    embedder=HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    return FAISS.from_documents(documents,embedder)
