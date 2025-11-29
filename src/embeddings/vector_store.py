from dotenv import load_dotenv
import os
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from pathlib import Path


load_dotenv()
ROOT = Path(__file__).resolve().parents[2]
    
def get_vector_store():
    DB_NAME = os.getenv("VECTOR_DB_NAME")
    embedding_model = os.getenv("EMBEDDING_MODEL")
    
    persist_drt = ROOT / "vector_index"
        
    embeddings = OpenAIEmbeddings(
        model= embedding_model,
    )
    
    vector_store = Chroma(
        collection_name = DB_NAME,
        embedding_function = embeddings,
        persist_directory = persist_drt,
    )
    
    return vector_store