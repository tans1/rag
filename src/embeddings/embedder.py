
from src.embeddings.vector_store import get_vector_store
from src.documents.loader import load_raw_document
from src.documents.preprocessor import clean_text
from src.documents.chunker import chunk_text
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()
async def embed_documents():
    raw_text = load_raw_document()    
    cleaned_text = clean_text(raw_text)
    documented_chunks = chunk_text(cleaned_text)
        
    vector_store = get_vector_store()
    uuids = [str(uuid4()) for _ in range(len(documented_chunks))]
    await vector_store.aadd_documents(documents = documented_chunks, ids=uuids)
    


    