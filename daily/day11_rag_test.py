from studybuddy.rag import rag_chain

answerable = [
    "Why do we use map-reduce summarization instead of stuff?",
    "What problem does self-attention solve in the Transformer paper?",
    "How does positional encoding work in a Transformer?",
    "Why do LLMs need retrieved context or chat history?",
    "How are multi-head attention outputs combined?",
]

unanswerable = [
    "What is the capital of Brazil?",
    "What was the final score of the 2026 IPL final?",
]

print("=== 5 Answerable Questions ===")
for i, q in enumerate(answerable, start=1):
    print(f"\nQ{i}: {q}")
    print(rag_chain.invoke(q))

print("\n=== 2 Unanswerable Questions (should say I don't know) ===")
for i, q in enumerate(unanswerable, start=1):
    print(f"\nU{i}: {q}")
    print(rag_chain.invoke(q))
