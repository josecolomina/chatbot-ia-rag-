import os
import glob
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma

load_dotenv()

DATA_PATH = "data"
DB_PATH = "chroma_db"

def load_documents():
    documents = []
    for file_path in glob.glob(os.path.join(DATA_PATH, "*")):
        if file_path.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())
        elif file_path.endswith(".txt") or file_path.endswith(".md"):
            loader = TextLoader(file_path)
            documents.extend(loader.load())
    return documents

def ingest_data():
    if not os.path.exists(DATA_PATH):
        os.makedirs(DATA_PATH)
        
    docs = load_documents()
    if not docs:
        print("No documents found in data/ directory.")
        return

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len,
    )
    chunks = text_splitter.split_documents(docs)

    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=DB_PATH
    )
    
    print(f"Successfully ingested {len(chunks)} chunks into {DB_PATH}.")

if __name__ == "__main__":
    ingest_data()
