from typing import List

from langchain_text_splitters import RecursiveCharacterTextSplitter



def chunk_text(text: str) -> List:
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size = 600,
        chunk_overlap = 100,
        length_function = len,
        is_separator_regex = False,
    )
    
    chunks = text_splitter.create_documents([text])

    return chunks