# Day 4 — Prompt Templates and Your First Chain

**Date:** Thu 24 Dec 2026  
**Topic:** ChatPromptTemplate, LCEL pipes (`|`), `StrOutputParser`, and `.batch()` workflows  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## Workflow vs. Agent
- In a **workflow**, you define the fixed steps and order in code; in an **agent**, the model decides which tools or steps to run next.

## What I Built
- `studybuddy/chains.py`: `explain_chain` and `study_chain` with system prompts kept inside `ChatPromptTemplate` objects.
- `daily/day04_run.py`: runs `explain_chain.invoke()` and `study_chain.batch()` over `tokens`, `temperature`, and `context window`.
