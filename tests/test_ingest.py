import pytest
from src.ingest import extract_pages
from src.models import Page


def test_extract_pages_returns_valid_pages():
    pages = extract_pages('data/attention-is-all-you-need.pdf')

    assert len(pages) == 15
    assert all(isinstance(p, Page) for p in pages)
    assert pages[0].page == 1
    assert 'Attention Is All You Need' in pages[0].text


def test_extract_pages_missing_file_raises():
    with pytest.raises(Exception):
        extract_pages('data/does-not-exist.pdf')
