import re
from src.models import Chunk


def _tokenize(text: str) -> list[str]:
    return re.findall(r'\w+', text.lower())


def search_chunks(
    chunks: list[Chunk],
    query: str,
    top_k: int = 5,
) -> list[Chunk]:
    """Return up to top_k chunks ranked by case-insensitive query term matches."""
    query_terms = _tokenize(query)
    if not query_terms or top_k <= 0:
        return []

    scored: list[tuple[int, Chunk]] = []
    for chunk in chunks:
        chunk_tokens = _tokenize(chunk.text)
        score = sum(chunk_tokens.count(term) for term in query_terms)
        if score > 0:
            scored.append((score, chunk))

    scored.sort(key=lambda pair: pair[0], reverse=True)
    return [chunk for _, chunk in scored[:top_k]]
