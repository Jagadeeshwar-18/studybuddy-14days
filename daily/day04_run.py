from studybuddy.chains import explain_chain, study_chain

print("=== explain_chain (school: embeddings) ===")
print(explain_chain.invoke({"level": "school", "topic": "embeddings"}))

topics = [
    {"level": "college", "topic": "tokens"},
    {"level": "college", "topic": "temperature"},
    {"level": "college", "topic": "context window"},
]

print("\n=== study_chain.batch() ===")
results = study_chain.batch(topics)
for item, bullets in zip(topics, results):
    print(f"\n[{item['topic']} ({item['level']})]")
    print(bullets)
