import streamlit as st
import os
from ai_logic import LearningAgent, load_question_bank

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(
    page_title="AI Tutoring Agent",
    page_icon="🎓",
    layout="wide"
)

# -------------------------------
# LOAD DATA
# -------------------------------
full_bank = load_question_bank()

# -------------------------------
# SESSION DEFAULTS
# -------------------------------
defaults = {
    "subject": None,
    "subdomain": None,
    "level_range": None,
    "agent": None,
    "question": None,
    "answered": False,
    "feedback": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -------------------------------
# SAVE FILE HELPER
# -------------------------------
def get_save_file():
    subject = st.session_state.subject

    if subject == "Physics":
        sub = st.session_state.subdomain.replace(" ", "_").lower()
        return f"physics_{sub}_progress.json"

    return f"{subject.lower()}_progress.json"


# -------------------------------
# TITLE
# -------------------------------
st.title("🎓 AI Tutoring Agent")
st.subheader("Adaptive Learning with AI")
st.divider()

# -------------------------------
# SUBJECT SELECTION
# -------------------------------
if st.session_state.subject is None:
    st.subheader("📚 Choose Subject")

    col1, col2 = st.columns(2)

    if col1.button("🇯🇵 Japanese", use_container_width=True):
        st.session_state.subject = "Japanese"

        agent = LearningAgent(full_bank, "Japanese")
        agent.load_model(get_save_file())

        st.session_state.agent = agent
        st.session_state.question = agent.choose_question()
        st.rerun()

    if col2.button("⚛️ Physics", use_container_width=True):
        st.session_state.subject = "Physics"
        st.rerun()

    st.stop()

# -------------------------------
# PHYSICS SUBDOMAIN
# -------------------------------
if (
    st.session_state.subject == "Physics"
    and st.session_state.subdomain is None
):
    st.subheader("⚛️ Choose Physics Subdomain")

    col1, col2, col3 = st.columns(3)

    if col1.button("Electrostatics", use_container_width=True):
        st.session_state.subdomain = "Electrostatics"
        st.session_state.level_range = (1, 6)

    if col2.button("Electric Field & Potential", use_container_width=True):
        st.session_state.subdomain = "Electric Field"
        st.session_state.level_range = (7, 12)

    if col3.button("Magnetism", use_container_width=True):
        st.session_state.subdomain = "Magnetism"
        st.session_state.level_range = (13, 18)

    if st.session_state.subdomain is not None:
        agent = LearningAgent(
            full_bank,
            "Physics",
            st.session_state.level_range
        )

        agent.load_model(get_save_file())

        st.session_state.agent = agent
        st.session_state.question = agent.choose_question()
        st.rerun()

    st.stop()

# -------------------------------
# CURRENT STATE
# -------------------------------
agent = st.session_state.agent
q = st.session_state.question
save_file = get_save_file()

# -------------------------------
# HEADER
# -------------------------------
if st.session_state.subject == "Physics":
    st.subheader(
        f"📘 {st.session_state.subject} → "
        f"{st.session_state.subdomain}"
    )
else:
    st.subheader(f"📘 {st.session_state.subject}")

st.write(f"🎯 Current Level: {agent.current_level}")
st.write(f"📈 Mastery: {agent.mastery[agent.current_level]:.2%}")

st.progress(agent.mastery[agent.current_level])

st.write(
    f"📝 Attempts: "
    f"{agent.history[agent.current_level]['attempts']}"
)

st.divider()

# -------------------------------
# QUESTION
# -------------------------------
st.subheader("🧠 Question")

st.markdown(
    f"<h2 style='text-align:center;'>{q['question']}</h2>",
    unsafe_allow_html=True
)

option = st.radio(
    "Choose your answer:",
    list(q["options"].keys()),
    format_func=lambda x: f"{x}: {q['options'][x]}"
)

# -------------------------------
# SUBMIT
# -------------------------------
if st.button("✅ Submit Answer") and not st.session_state.answered:
    correct = agent.evaluate(q, option)
    agent.adapt()
    agent.save_model(save_file)

    if correct:
        st.session_state.feedback = ("success", "✅ Correct!")
    else:
        st.session_state.feedback = (
            "error",
            f"❌ Wrong! Correct answer is {q['answer']}\n\n"
            f"💡 {q['explanation']}"
        )

    st.session_state.answered = True
    st.rerun()

# -------------------------------
# FEEDBACK
# -------------------------------
if st.session_state.feedback:
    msg_type, msg_text = st.session_state.feedback

    if msg_type == "success":
        st.success(msg_text)
        correct_flag = True
    else:
        st.error(msg_text)
        correct_flag = False

    st.info(agent.generate_xai_report(correct_flag))

# -------------------------------
# NEXT QUESTION
# -------------------------------
if st.session_state.answered:
    if st.button("➡️ Next Question"):
        st.session_state.question = agent.choose_question()
        st.session_state.answered = False
        st.session_state.feedback = None
        st.rerun()

# -------------------------------
# GOAL
# -------------------------------
if agent.goal_achieved():
    st.balloons()
    st.success("🎉 Final learning goal achieved!")

# -------------------------------
# FOOTER
# -------------------------------
st.divider()

col1, col2 = st.columns(2)

if col1.button("🔄 Change Subject", use_container_width=True):
    for key in defaults:
        st.session_state[key] = defaults[key]
    st.rerun()

if col2.button("🗑 Restart Progress", use_container_width=True):
    if os.path.exists(save_file):
        os.remove(save_file)

    for key in ["agent", "question", "answered", "feedback"]:
        st.session_state[key] = defaults[key]

    if st.session_state.subject == "Physics":
        st.session_state.subdomain = None

    st.rerun()