## Multi-turn conversation,  Study Assistant RAG

A RAG system built with Python, FastAPI, OpenAI models, and a local Chroma vector database. The system loads PDF documents, preprocesses them, chunks them, embeds them, and serves accurate multi-turn answers using Redis-based chat history.

Lightweight, fast, and production-ready.

### Features
- PDF ingestion + preprocessing
- Text cleaning + chunking
- Chroma vector store (persistent)
- Hybrid search + ranking pipeline
- Structured prompts
- Multi-turn conversation with Redis chat history
- FastAPI server
- unit tests
- Works with OpenAI or local LLMs
