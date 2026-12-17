from re import search
from src.models import Chunk
from src.retrieve import search_chunks


def _sample_chunks() -> list[Chunk]:
    return [
        Chunk(
            chunk_id='attn_p1_c0',
            source='attention-is-all-you-need.pdf',
            page=1,
            text='The Transformer relies entirely on self-attention to draw global dependencies.',
            token_count=12,
        ),
        Chunk(
            chunk_id='attn_p2_c0',
            source='attention-is-all-you-need.pdf',
            page=2,
            text='Recurrent neural networks compute hidden states sequentially.',
            token_count=12,
        ),
        Chunk(
            chunk_id='attn_p3_c0',
            source='attention-is-all-you-need.pdf',
            page=3,
            text='Multi-head attention allows the model to attend to different subspaces. Attention is key.',
            token_count=12,
        ),
    ]


def test_search_chunks_ranks_by_term_hits_and_respects_top_k():
    chunks = _sample_chunks()

    ranked = search_chunks(chunks, query='attention', top_k=2)
    assert [c.chunk_id for c in ranked] == ['attn_p3_c0', 'attn_p1_c0']

    limited = search_chunks(chunks, query='attention', top_k=1)
    assert [c.chunk_id for c in limited] == ['attn_p3_c0']


def test_search_chunks_returns_empty_for_no_matches_or_blank_query():
    chunks = _sample_chunks()
    assert search_chunks(chunks, query='quantum') == []
    assert search_chunks(chunks, query='    ') == []
