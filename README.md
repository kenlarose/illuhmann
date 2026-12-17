# illuhmann

A dynamic, AI-assisted Zettelkasten for pulling accurately cited research quotes out of a local library of papers and ebooks.

## Why This Exists

Niklas Luhmann's Zettelkasten method is great for connecting ideas, but managing physical index cards or manually curating an Obsidian vault gets brittle fast once you have dozens of papers and technical books.

`illuhmann` bridges the gap: give it a topic, and it surfaces high-signal, **verbatim** quotes from your local literature library—verified against the source text and paired with deterministic APA 7th references and in-text parenthetical citations so you can synthesize real sources into your own writing without second-guessing the receipts.

## Core Design Goals

* **Signal Over Noise:** Pull substantive, meaningful passages on a topic rather than superficial keyword hits.
* **Zero Quote Distortion:** Multi-step retrieval and verification checks ensure every returned quote matches the source PDF word-for-word.
* **Deterministic Citations:** Bibliographic metadata is resolved cleanly from local library records (Zotero/BibTeX) rather than guessed by an LLM.
* **Measured & Testable:** Backed by an automated validation harness tracking quote fidelity, topic relevance, and latency.

## Architecture

- **`src/models.py`** — Pydantic `BaseModel` schemas (`Page`, `Chunk`) enforcing runtime data contracts and citation provenance across pipeline stages.
- **`src/ingest.py`** — Page-level PDF text extraction via PyMuPDF (`pymupdf`), returning validated `Page` objects.
- **`src/chunker.py`** — Token-aware sliding-window chunking using `tiktoken` (`cl100k_base`) with configurable overlap and preserved page/source metadata.
- **`tests/`** — Deterministic `pytest` unit and integration suite covering ingestion and chunking invariants.

## Quick Start

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
