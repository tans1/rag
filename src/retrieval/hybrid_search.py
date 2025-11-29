"""
1. semantic vector search 
2. mmr search
"""
from typing import List, Tuple, Optional, Dict
from langchain_core.documents import Document
import asyncio



TOP_K_SIMILARITY = 12
TOP_K_MMR = 12
DEDUP_KEY_LENGTH = 200




async def fetch_similarity(vector_store, query: str) -> List[Tuple[Document, float]]:
    return await vector_store.asimilarity_search_with_relevance_scores(
        query=query,
        k=TOP_K_SIMILARITY
    )
async def fetch_mmr(vector_store, query: str) -> List[Document]:
    return await vector_store.amax_marginal_relevance_search(
        query=query,
        k=TOP_K_MMR,
        fetch_k=TOP_K_MMR * 2
    )

def merge_results(
    similarity: List[Tuple[Document, Optional[float]]],
    mmr_docs: List[Document]
) -> List[Tuple[Document, Optional[float]]]:
    
    merged: Dict[str, Dict] = {}

    for doc, score in similarity:
        key = doc.page_content[:DEDUP_KEY_LENGTH]
        if key not in merged:
            merged[key] = {"doc": doc, "score": score}

    for doc in mmr_docs:
        key = doc.page_content[:DEDUP_KEY_LENGTH]
        if key not in merged:
            merged[key] = {"doc": doc, "score": None}

    return [(entry["doc"], entry["score"]) for entry in merged.values()]


async def hybrid_search(vector_store, query):
    similarity_task = fetch_similarity(vector_store, query)
    mmr_task = fetch_mmr(vector_store, query)

    similarity_results, mmr_docs = await asyncio.gather(
        similarity_task, mmr_task
    )

    merged = merge_results(similarity_results, mmr_docs)
    return merged