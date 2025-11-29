from src.embeddings.embedder import embed_documents
import asyncio

async def main():
    await embed_documents()
    


if __name__ == "__main__":
    asyncio.run(main())