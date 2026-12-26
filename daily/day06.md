# Day 6 — A Chatbot That Remembers

**Date:** Sat 26 Dec 2026  
**Topic:** Stateless LLMs, chat history, trimming windows, and system-prompt personas  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Built
- `studybuddy/chat.py`: `chat(history, user_text, ...)` with persona `SystemMessage`, `trim_history()`, and `AIMessage`/`HumanMessage` tracking.
- `daily/day06_chat.py`: demonstrates recall with full history vs. forgetting early facts (name/exam) after trimming to the last 4 messages.

## Cost & Memory Trade-off
- Sending full history every turn grows token usage linearly; trimming to the last few messages caps cost at the expense of early context (which RAG/summary memory solves later).
