# illuhmann — Engineering & Agent Guidelines

## Architecture & Conventions
- **Data Contracts:** All shared schemas (`Page`, `Chunk`, etc.) live in `src/models.py` as Pydantic `BaseModel` classes. Never pass raw untyped dicts between pipeline stages.
- **Module Layout:** Core pipeline code lives in `src/`. Unit and integration tests live in `tests/`.
- **Tokenization:** Chunking uses `tiktoken` (`cl100k_base`) with sliding-window overlap and preserved page/source provenance.

## Development Workflow (TDD)
- Write a failing test in `tests/` before implementing new functionality in `src/`.
- Run tests from the repo root using: `python -m pytest`
- All tests must pass before committing.
