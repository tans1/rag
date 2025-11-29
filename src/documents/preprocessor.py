import re
import unicodedata
from collections import Counter


def clean_text(raw_text: str):
    text = unicodedata.normalize("NFKD", raw_text) 

    lines = text.split("\n")
    freq = Counter(lines)

    boilerplate = {line for line, count in freq.items()
                   if count > 3 and 5 <= len(line) <= 100}

    lines = [line for line in lines if line not in boilerplate]
    text = "\n".join(lines)

    text = re.sub(r"\b(?:Page)?\s*\d+\b", "", text, flags=re.IGNORECASE)

    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)

    text = re.sub(r"[•●▪]", "", text)         
    text = re.sub(r"[^\x00-\x7F]+", " ", text)  # non-ASCII

    text = re.sub(r"\s+", " ", text).strip()

    return text
