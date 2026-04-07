import streamlit as st
from llm_model import generate_question
from prompts import build_prompt
from difficulty import update_difficulty

# Session initialization
if "difficulty" not in st.session_state:
    st.session_state.difficulty = "easy"
    st.session_state.score = 0
    st.session_state.total = 0
    st.session_state.current_q = None

st.title("🧠 Smart Quiz Generator (AI)")

topic = st.selectbox("Select Topic", ["Python", "DBMS", "Aptitude"])

st.write(f"Difficulty: {st.session_state.difficulty}")
st.write(f"Score: {st.session_state.score}/{st.session_state.total}")

# Generate question
if st.button("Get Question"):
    prompt = build_prompt(topic, st.session_state.difficulty)
    st.session_state.current_q = generate_question(prompt)

# Show question
if st.session_state.current_q:
    q = st.session_state.current_q

    st.subheader(q["question"])

    selected = st.radio("Choose answer:", q["options"])

    if st.button("Submit"):
        st.session_state.total += 1

        if selected == q["answer"] or selected.endswith(q["answer"]):
            st.success("Correct!")
            st.session_state.score += 1
            st.session_state.difficulty = update_difficulty(
                st.session_state.difficulty, True
            )
        else:
            st.error(f"Wrong! Correct answer: {q['answer']}")
            st.session_state.difficulty = update_difficulty(
                st.session_state.difficulty, False
            )

        st.session_state.current_q = None
        st.rerun()