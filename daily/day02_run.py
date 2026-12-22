from studybuddy.llm import get_llm

question = "Explain what an LLM is in 3 short lines."
personas = {
    "Patient Teacher": "You are a patient teacher for absolute beginners.",
    "Strict Examiner": "You are a strict university examiner. Be terse and demanding.",
    "Cricket Friend": "You are a friend who explains everything using cricket analogies.",
}

for name, system_prompt in personas.items():
    llm = get_llm(temperature=0.3)
    reply = llm.invoke([("system", system_prompt), ("human", question)])
    print(f"\n=== {name} (temp=0.3) ===\n{reply.content}")

for temp in (0, 1):
    llm = get_llm(temperature=temp)
    reply = llm.invoke([("system", personas["Cricket Friend"]), ("human", question)])
    print(f"\n=== Cricket Friend (temp={temp}) ===\n{reply.content}")
