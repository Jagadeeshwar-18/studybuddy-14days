from studybuddy.chains import make_flashcards, make_quiz

topic = "prompt templates and structured output"

print(f"=== Flashcards: {topic} ===")
cards = make_flashcards(topic=topic, count=5)
for i, card in enumerate(cards.cards, start=1):
    print(f"{i}. Q: {card.question}")
    print(f"   A: {card.answer}")

print(f"\n=== Quiz: {topic} ===")
quiz = make_quiz(topic=topic, count=3)
score = 0

for i, q in enumerate(quiz.questions, start=1):
    assert 0 <= q.answer_index <= 3, f"Invalid answer_index {q.answer_index}"
    print(f"\nQ{i}: {q.question}")
    for opt_idx, option in enumerate(q.options):
        print(f"  [{opt_idx}] {option}")

    while True:
        raw = input("Your choice (0-3): ").strip()
        if raw in {"0", "1", "2", "3"}:
            choice = int(raw)
            break
        print("Enter a number from 0 to 3.")

    if choice == q.answer_index:
        score += 1
        print("Correct!")
    else:
        print(f"Incorrect. Correct answer: [{q.answer_index}] {q.options[q.answer_index]}")
    print(f"Note: {q.explanation}")

print(f"\nFinal Score: {score}/{len(quiz.questions)}")
