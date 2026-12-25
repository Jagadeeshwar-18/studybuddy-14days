# Day 5 — Structured Output: Flashcards and Quizzes

**Date:** Fri 25 Dec 2026  
**Topic:** Pydantic models, `with_structured_output()`, index validation (`0-3`), and terminal quiz  
**Repo:** https://github.com/Jagadeeshwar-18/studybuddy-14days

## What I Built
- `studybuddy/schemas.py`: `Flashcard`, `FlashcardSet`, `QuizQuestion`, and `QuizSet` with field constraints (`0 <= answer_index <= 3`, 4 options).
- `studybuddy/chains.py`: added `make_flashcards()` and `make_quiz()` with runtime validation.
- `daily/day05_quiz.py`: generates 5 flashcards and runs a scored 3-question quiz in the terminal.

## Validation & Edge Cases
- Free-text outputs can break parsers or return out-of-range option indices; explicit Pydantic bounds plus a `0..3` guard prevent bad quiz states from reaching the UI.
