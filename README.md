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

## Status

Early scaffolding (`v0.1`):
- [x] Page-level PDF text extraction (`ingest.py`)
- [ ] Deterministic Zotero/BibTeX metadata linking
- [ ] Hybrid retrieval + Critic quote-verification loop
- [ ] Automated Pytest validation harness
