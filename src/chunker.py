import tiktoken
from src.models import Chunk, Page


def chunk_pages(
    pages: list[Page],
    source: str,
    max_tokens: int = 256,
    overlap: int = 40,
) -> list[Chunk]:
    if overlap >= max_tokens:
        raise ValueError('overlap must be smaller than max_tokens')

    enc = tiktoken.get_encoding('cl100k_base')
    stride = max_tokens - overlap
    chunks: list[Chunk] = []

    for page_obj in pages:
        page_num = page_obj.page
        tokens = enc.encode(page_obj.text)

        for idx, start in enumerate(range(0, len(tokens), stride)):
            window = tokens[start : start + max_tokens]
            if not window:
                continue

            # skip pages with only white space
            chunk_text = enc.decode(window).strip()
            if not chunk_text:
                continue

            chunks.append(
                Chunk(
                    chunk_id=f"{source}_p{page_num}_c{idx}",
                    source=source,
                    page=page_num,
                    text=chunk_text,
                    token_count=len(window),
                )
            )
            # Stop once the window reaches the end of the page
            if start + max_tokens >= len(tokens):
                break

    return chunks

