from langchain_core.documents import Document
from langchain_core.retrievers import BaseRetriever
from src.retrieval.vector_search import vector_search
import asyncio

class Retriever(BaseRetriever):
    def _get_relevant_documents(self, query: str) -> list[Document]:
        docs = vector_search(query)
        return [doc for doc, score in docs]

    async def _aget_relevant_documents(self, query: str) -> list[Document]:
        docs = await vector_search(query)
        return [doc for doc, score in docs]