from src.embeddings.vector_store import get_vector_store
from typing import List, Tuple, Optional
from langchain_core.documents import Document

from src.embeddings.vector_store import get_vector_store
from src.retrieval.hybrid_search import hybrid_search


THRESHOLD = 0.28
FINAL_K = 5


def filter_by_threshold( merged: List[Tuple[Document, Optional[float]]] ) -> List[Tuple[Document, float]]:    
    filtered = []
    for doc, score in merged:
        if score is None:
            filtered.append((doc, 0.25))
        elif score >= THRESHOLD:
            filtered.append((doc, score))

    return filtered


def sort_and_trim(
    filtered: List[Tuple[Document, float]],
    k: int = FINAL_K
) -> List[Tuple[Document, float]]:
    filtered.sort(key=lambda x: x[1], reverse=True)
    return filtered[:k]



async def vector_search(query: str) -> List[Tuple[Document, float]]:
    vector_store = get_vector_store()

    db_search_result = await hybrid_search(vector_store, query)
    filtered = filter_by_threshold(db_search_result)

    if not filtered:
        return []

    sorted_docs = sort_and_trim(filtered)
    return sorted_docs
