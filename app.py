import streamlit as st
from langchain_core.messages import BaseMessage, HumanMessage
from studybuddy.chains import (
    build_explain_chain,
    make_flashcards,
    make_quiz,
    summarise_map_reduce,
    summarise_stuff,
)
from studybuddy.chat import DEFAULT_PERSONA, chat
from studybuddy.loaders import load_all
from studybuddy.rag import ask_notes

st.set_page_config(page_title="StudyBuddy v0.2", page_icon="📚", layout="wide")
st.title("StudyBuddy v0.2")
st.caption("14 Days of AI Agents — Chat, Explain, Flashcards, Notes Summary & RAG with Sources")

if "history" not in st.session_state:
    st.session_state.history = []
if "flashcards" not in st.session_state:
    st.session_state.flashcards = None
if "quiz" not in st.session_state:
    st.session_state.quiz = None
if "last_explanation" not in st.session_state:
    st.session_state.last_explanation = ""
if "notes_summary" not in st.session_state:
    st.session_state.notes_summary = ""
if "rag_history" not in st.session_state:
    st.session_state.rag_history = []
if "mode" not in st.session_state:
    st.session_state.mode = "Ask my notes"

with st.sidebar:
    st.header("Controls")
    mode = st.radio("Mode", ["Ask my notes", "Chat", "Explain", "Flashcards", "Notes"], key="mode")
    provider = st.selectbox("Provider", ["groq", "ollama"], index=0)
    max_history = st.slider("History turns kept (messages)", min_value=2, max_value=20, value=6, step=2)
    persona = st.text_area("Persona (System Prompt)", value=DEFAULT_PERSONA, height=120)

    st.divider()
    topic = st.text_input("Study Topic", value="RAG & Vector Stores")
    level = st.selectbox("Level", ["school", "college", "professional"], index=1)

    col1, col2 = st.columns(2)
    with col1:
        explain_clicked = st.button("Explain", use_container_width=True)
    with col2:
        cards_clicked = st.button("Flashcards", use_container_width=True)

    summary_method = st.selectbox("Summary Method", ["stuff", "map-reduce"], index=0)
    notes_clicked = st.button("Summarise my notes", use_container_width=True)

    if st.button("Clear Chat", use_container_width=True):
        st.session_state.history = []
        st.session_state.rag_history = []
        st.rerun()

if explain_clicked:
    with st.spinner("Generating explanation..."):
        chain = build_explain_chain(provider=provider, temperature=0.3)
        st.session_state.last_explanation = chain.invoke({"level": level, "topic": topic})
    st.session_state.mode = "Explain"
    st.rerun()

if cards_clicked:
    with st.spinner("Generating flashcards & quiz..."):
        st.session_state.flashcards = make_flashcards(topic=topic, count=5, provider=provider)
        st.session_state.quiz = make_quiz(topic=topic, count=3, provider=provider)
    st.session_state.mode = "Flashcards"
    st.rerun()

if notes_clicked:
    with st.spinner("Loading and summarising data/ documents..."):
        docs = load_all("data")
        if not docs:
            st.session_state.notes_summary = "No PDF or TXT/MD files found in data/."
        elif summary_method == "stuff":
            combined = "\n\n".join(d.page_content for d in docs)
            st.session_state.notes_summary = summarise_stuff(combined, provider=provider)
        else:
            st.session_state.notes_summary = summarise_map_reduce(docs, provider=provider)
    st.session_state.mode = "Notes"
    st.rerun()

if mode == "Ask my notes":
    st.subheader("Ask my notes (RAG with Sources)")
    for entry in st.session_state.rag_history:
        with st.chat_message("user"):
            st.markdown(entry["question"])
        with st.chat_message("assistant"):
            st.markdown(entry["answer"])
            with st.expander("Sources"):
                for idx, doc in enumerate(entry["sources"], start=1):
                    src = doc.metadata.get("source", "unknown")
                    page = doc.metadata.get("page", "-")
                    st.markdown(f"**[{idx}] `{src}` — page `{page}`**")
                    st.caption(doc.page_content[:400])

    rag_q = st.chat_input("Ask a question grounded in your data/ notes...")
    if rag_q:
        with st.chat_message("user"):
            st.markdown(rag_q)
        with st.chat_message("assistant"):
            with st.spinner("Retrieving passages and generating answer..."):
                answer, docs = ask_notes(rag_q, k=4, search_type="similarity", provider=provider)
                st.markdown(answer)
                with st.expander("Sources"):
                    for idx, doc in enumerate(docs, start=1):
                        src = doc.metadata.get("source", "unknown")
                        page = doc.metadata.get("page", "-")
                        st.markdown(f"**[{idx}] `{src}` — page `{page}`**")
                        st.caption(doc.page_content[:400])
        st.session_state.rag_history.append(
            {"question": rag_q, "answer": answer, "sources": docs}
        )

elif mode == "Chat":
    history: list[BaseMessage] = st.session_state.history
    for msg in history:
        role = "user" if isinstance(msg, HumanMessage) else "assistant"
        with st.chat_message(role):
            st.markdown(str(msg.content))

    user_text = st.chat_input("Ask StudyBuddy anything...")
    if user_text:
        with st.chat_message("user"):
            st.markdown(user_text)
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                reply, updated = chat(
                    history=history,
                    user_text=user_text,
                    persona=persona,
                    max_messages=max_history,
                    provider=provider,
                )
                st.markdown(reply)
        st.session_state.history = updated

elif mode == "Explain":
    st.subheader(f"Explain: {topic} ({level})")
    if st.session_state.last_explanation:
        st.markdown(st.session_state.last_explanation)
    else:
        st.info("Click **Explain** in the sidebar to generate a level-matched explanation.")

elif mode == "Notes":
    st.subheader(f"Notes Summary ({summary_method})")
    if st.session_state.notes_summary:
        st.markdown(st.session_state.notes_summary)
    else:
        st.info("Click **Summarise my notes** in the sidebar to summarise files in data/.")

else:
    st.subheader(f"Flashcards & Quiz: {topic}")
    card_set = st.session_state.flashcards
    if card_set:
        for i, card in enumerate(card_set.cards, start=1):
            with st.expander(f"Card {i}: {card.question}"):
                st.write(card.answer)
    else:
        st.info("Click **Flashcards** in the sidebar to generate 5 cards and a 3-question quiz.")

    quiz_set = st.session_state.quiz
    if quiz_set:
        st.divider()
        st.markdown("### Quick Quiz")
        for i, q in enumerate(quiz_set.questions, start=1):
            choice = st.radio(
                f"Q{i}. {q.question}",
                options=q.options,
                key=f"quiz_q_{i}",
            )
            if st.button(f"Check Q{i}", key=f"check_q_{i}"):
                chosen_idx = q.options.index(choice)
                if chosen_idx == q.answer_index:
                    st.success("Correct!")
                else:
                    st.error(f"Incorrect. Answer: {q.options[q.answer_index]}")
                st.caption(q.explanation)
