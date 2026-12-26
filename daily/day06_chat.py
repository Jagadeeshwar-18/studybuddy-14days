from langchain_core.messages import BaseMessage
from studybuddy.chat import chat

history: list[BaseMessage] = []

turns = [
    "Hi, I'm Jagadeeshwar and my next exam prep target is RRB NTPC CBT-1 in early 2027.",
    "Explain the difference between LCEL pipes and LangGraph in 2 lines.",
    "Give me one quick revision tip for SQL window functions.",
    "What is my name and which exam am I preparing for?",
]

print("=== Phase A: Full History (max_messages=20) ===")
for turn in turns:
    reply, history = chat(history, turn, max_messages=20)
    print(f"You: {turn}")
    print(f"Bot: {reply}\n")

print("=== Phase B: Trimmed History (max_messages=4) ===")
trimmed_history = history[-4:]
probe = "Quick check: do you still remember my name and exam date from the start?"
reply, _ = chat(trimmed_history, probe, max_messages=4)
print(f"Last 4 messages fed -> Bot: {reply}")
