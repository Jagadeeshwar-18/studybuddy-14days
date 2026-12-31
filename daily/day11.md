# Day 11 — Build a RAG Chatbot With Sources (StudyBuddy v0.2)

**Date:** Thu 31 Dec 2026  
**Topic:** Closed-book vs. open-book LLMs, Retrieve → Augment → Generate, grounding with citations, and honest "I don't know" refusals  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Built
- `studybuddy/rag.py`: `rag_chain` and `ask_notes()` powered by `studybuddy/kb.py`'s Chroma retriever (`temperature=0.0` for grounded answers).
- `daily/day11_rag_test.py`: tests 5 answerable questions (verifying file/page citations) and 2 unanswerable questions (verifying `"I don't know from these notes."`).
- `app.py`: upgraded to **StudyBuddy v0.2** with an **Ask my notes** mode and an expandable **Sources** panel.

## Grounding Test Results
- Fill in your actual cited sources/pages and whether U1 & U2 returned `"I don't know from these notes."` after running `python daily\day11_rag_test.py`.
