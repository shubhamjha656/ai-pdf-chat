from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings
import os
from dotenv import load_dotenv

load_dotenv()

CHROMA_DB_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "chroma_db")

def get_vector_store():
    # Make sure OPENAI_API_KEY is in your .env file
    embeddings = OpenAIEmbeddings()
    vector_store = Chroma(
        collection_name="pdf_chat",
        embedding_function=embeddings,
        persist_directory=CHROMA_DB_DIR
    )
    return vector_store

def get_retriever():
    vs = get_vector_store()
    return vs.as_retriever(search_kwargs={"k": 4})
