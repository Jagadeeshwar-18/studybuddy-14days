# Day 10 — Vector Stores and Retrievers

**Date:** Wed 30 Dec 2026  
**Topic:** Persistent Chroma vector store, semantic search, `k=2` vs `k=6`, and similarity vs. MMR  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Built
- `studybuddy/kb.py`: added `build_index()` (only embeds/adds documents when the Chroma collection is empty to avoid duplicates) and `get_retriever(k, search_type)`.
- `.gitignore`: added `chroma_db/` so the local vector index is not committed to Git.
- `daily/day10_retrieve.py`: runs 5 topic queries and compares `k=2` vs `k=6` and `similarity` vs `mmr`.

## 5-Question Retrieval Check
| # | Question | Top Source / Page | Relevant? |
| --- | --- | --- | --- |
| Q1 | Why do we use map-reduce summarization instead of stuff? | - | Fill from run |
| Q2 | What problem does self-attention solve in the Transformer paper? | - | Fill from run |
| Q3 | How does positional encoding work in a Transformer? | - | Fill from run |
| Q4 | Why do LLMs need retrieved context or chat history? | - | Fill from run |
| Q5 | How are multi-head attention outputs combined? | - | Fill from run |

## `k` and MMR Notes
- **`k=2` vs `k=6`:** `k=2` keeps prompts short and focused; `k=6` improves recall on multi-part questions but adds more context tokens and occasional noise.
- **Similarity vs. MMR:** Normal similarity can return multiple near-duplicate chunks from the same section; MMR keeps results relevant while increasing diversity across pages.
