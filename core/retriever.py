from langchain_community.document_loaders import DirectoryLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os

POLICIES_DIR = "policies/"
VECTORSTORE_PATH = "data/vectorstore"

def load_policies():
    loader = DirectoryLoader(
        POLICIES_DIR,
        glob="*.txt",
        loader_cls=TextLoader
    )
    documents = loader.load()
    print(f"Loaded {len(documents)} policy documents")
    return documents

def build_vectorstore(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = FAISS.from_documents(chunks, embeddings)
    vectorstore.save_local(VECTORSTORE_PATH)
    print(f"Vectorstore built and saved with {len(chunks)} chunks")
    return vectorstore

def load_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    vectorstore = FAISS.load_local(
        VECTORSTORE_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )
    return vectorstore

def get_retriever(k=3):
    if os.path.exists(VECTORSTORE_PATH):
        vectorstore = load_vectorstore()
    else:
        documents = load_policies()
        vectorstore = build_vectorstore(documents)
    
    return vectorstore.as_retriever(search_kwargs={"k": k})