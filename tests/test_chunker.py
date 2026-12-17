from src.chunker import chunk_pages
from src.models import Chunk, Page


def test_chunks_respect_token_limit():
    # ~100 words should split into multiple chunks when max_tokens=30
    pages = [Page(page=1, text='attention' * 100)]
    chunks = chunk_pages(pages, source='test.pdf', max_tokens=30, overlap=5)

    assert len(chunks) > 1
    assert all(isinstance(c, Chunk) for c in chunks)
    assert all(0 < c.token_count <= 30 for c in chunks)


def test_chunks_skip_empty_pages():
    pages = [Page(page=1, text='    \n\t    '), Page(page=2, text=' ')]
    chunks = chunk_pages(pages, source='blank.pdf', max_tokens=30, overlap=5)
    assert chunks == []
