import pytest
from src.models import Chunk
from src.store import load_chunks, save_chunks


def test_save_and_load_chunks_roundtrip(tmp_path):
    chunks = [
        Chunk(
            chunk_id='attention_p1_c0',
            source='attention-is-all-you-need.pdf',
            page=1,
            text='Attention Is All You Need',
            token_count=5,
        ),
        Chunk(
            chunk_id='attention_p1_c1',
            source='attention-is-all-you-need.pdf',
            page=1,
            text='The dominant sequence transduction models...',
            token_count=7,
        ),
    ]
    out_file = tmp_path / 'chunks.jsonl'
    save_chunks(chunks, out_file)
    loaded = load_chunks(out_file)
    assert loaded == chunks


def test_load_chunks_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_chunks(tmp_path / 'does_not_exist.jsonl')


def test_save_and_load_empty_chunks(tmp_path):
    out_file = tmp_path / 'empty.jsonl'
    save_chunks([], out_file)
    loaded = load_chunks(out_file)
    assert loaded == []
