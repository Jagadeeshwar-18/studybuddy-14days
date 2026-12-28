# Day 8 — Load Your Documents and Summarise Them

**Date:** Mon 28 Dec 2026  
**Topic:** Document loaders, metadata, stuff vs. map-reduce summarisation  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## Stuff vs. Map-Reduce Comparison
- **Stuff:** Faster and simpler (1 LLM call on truncated text), best for short notes or quick web previews, but risks losing tail details.
- **Map-reduce:** More complete across multi-page PDFs because each page is summarised before synthesis, at the cost of extra calls and higher latency.

## What I Built
- `studybuddy/loaders.py`: `load_all(folder)` for PDF/TXT/MD files and `load_web_page(url)`.
- `studybuddy/chains.py`: `summarise_chain`, `summarise_stuff()`, and `summarise_map_reduce()`.
- `daily/day08_notes.py`: loads PDF, web, and TXT docs, prints counts/metadata, and benchmarks both methods.
- `app.py`: added **Summarise my notes** sidebar button and synced `st.session_state.mode`.
