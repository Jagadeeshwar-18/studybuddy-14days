# Day 9 — Split Text and Turn It Into Embeddings

**Date:** Tue 29 Dec 2026  
**Topic:** `RecursiveCharacterTextSplitter`, chunk size/overlap, local Hugging Face embeddings, and cosine similarity  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Built
- `studybuddy/kb.py`: `split_docs(docs, chunk_size=1000, chunk_overlap=200)` and `get_embeddings()` using `sentence-transformers/all-MiniLM-L6-v2`.
- `daily/day09_bench.py`: benchmarks chunk sizes `300`, `1000`, and `2000` on `data/` and prints a 6x6 cosine similarity matrix.

## Chosen Chunk Size & Reason
- **Chosen:** `chunk_size=1000`, `chunk_overlap=200`.
- **Why:** `300` fragments definitions mid-sentence too often, while `2000` packs multiple unrelated ideas into one vector; `1000/200` keeps full thoughts together with overlap so answers do not split across boundaries.
