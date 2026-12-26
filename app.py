import streamlit as st
from chatbot import get_response

# ---------- Page configuration ----------
st.set_page_config(
    page_title="AI Career Guider",
    page_icon="🎓",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;700;800&display=swap');

html, body, .stApp, .stMarkdown, button, textarea, input {
    font-family: 'Plus Jakarta Sans', sans-serif;
}
.stApp {
    background:
        radial-gradient(circle at 12% 8%, rgba(139,92,246,.28), transparent 38%),
        radial-gradient(circle at 90% 18%, rgba(34,211,238,.18), transparent 36%),
        #0B1020;
    color: #E8EAF6;
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stBottom"] > div { background: #0B1020; }

/* Hero banner */
.hero {
    text-align: center;
    padding: 2.2rem 1.5rem;
    margin-bottom: 1.5rem;
    border-radius: 24px;
    background: linear-gradient(135deg, #6D28D9, #4F46E5 55%, #0891B2);
    box-shadow: 0 18px 45px rgba(79,70,229,.35);
    animation: rise .7s ease-out;
}
.hero .icon { font-size: 3rem; }
.hero .title { font-size: 2.3rem; font-weight: 800; color: #fff; line-height: 1.2; }
.hero .subtitle { color: rgba(255,255,255,.85); margin-top: .5rem; }

@keyframes rise {
    from { opacity: 0; transform: translateY(14px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* Chat bubbles */
[data-testid="stChatMessage"] {
    background: rgba(255,255,255,.05);
    border: 1px solid rgba(255,255,255,.09);
    border-radius: 18px;
    padding: 1rem 1.1rem;
    animation: rise .35s ease-out;
}

/* Buttons */
.stButton > button, .stDownloadButton > button {
    width: 100%;
    min-height: 3.2rem;
    border-radius: 14px;
    border: 1px solid rgba(139,92,246,.45);
    background: rgba(139,92,246,.10);
    color: #E8EAF6;
    transition: all .2s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    transform: translateY(-2px);
    border-color: #22D3EE;
    color: #fff;
    box-shadow: 0 8px 22px rgba(34,211,238,.22);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #10162C;
    border-right: 1px solid rgba(255,255,255,.08);
}
</style>
""",
    unsafe_allow_html=True,
)

# ---------- Session state ----------
if "history" not in st.session_state:
    st.session_state.history = []
if "pending" not in st.session_state:
    st.session_state.pending = None

AVATARS = {"human": "🧑‍🎓", "ai": "🤖"}

SUGGESTIONS = [
    ("💻 Tech careers", "What are the best career options in technology?"),
    ("🧭 Find my path", "How do I choose a career that suits me?"),
    ("📄 Resume tips", "How can I write a strong resume as a student?"),
    ("🎤 Interview prep", "How should I prepare for my first job interview?"),
]


def ask(prompt):
    """Queue a suggested question so it runs like a typed one."""
    st.session_state.pending = prompt


def clear_chat():
    st.session_state.history = []
    st.session_state.pending = None


# ---------- Hero ----------
st.markdown(
    """
<div class="hero">
    <div class="icon">🎓</div>
    <div class="title">AI Career Guider</div>
    <div class="subtitle">Ask me anything about career guidance and education.</div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------- Input ----------
typed = st.chat_input("Ask a career-related question...")
question = typed or st.session_state.pending
st.session_state.pending = None

# ---------- Starter questions (empty chat only) ----------
if not st.session_state.history and not question:
    st.markdown("##### ✨ Try one of these")
    columns = st.columns(2)
    for i, (label, prompt) in enumerate(SUGGESTIONS):
        columns[i % 2].button(label, key=f"suggestion_{i}", help=prompt,
                              on_click=ask, args=(prompt,))

# ---------- Previous conversation ----------
for role, message in st.session_state.history:
    with st.chat_message("user" if role == "human" else "assistant",
                         avatar=AVATARS[role]):
        st.markdown(message)

# ---------- New question ----------
if question:
    with st.chat_message("user", avatar=AVATARS["human"]):
        st.markdown(question)

    with st.chat_message("assistant", avatar=AVATARS["ai"]):
        try:
            with st.spinner("Thinking..."):
                response = get_response(question, st.session_state.history)
        except Exception as error:
            st.error(f"Sorry, I couldn't get a response. Details: {error}")
        else:
            st.markdown(response)
            st.session_state.history.append(("human", question))
            st.session_state.history.append(("ai", response))

# ---------- Sidebar (drawn last so it includes the newest reply) ----------
with st.sidebar:
    st.markdown("## 🎓 Career Guider")
    st.caption("Your study and career companion")

    asked = sum(1 for role, _ in st.session_state.history if role == "human")
    st.metric("Questions asked", asked)

    st.button("🗑️ Clear Conversation", on_click=clear_chat)

    if st.session_state.history:
        transcript = "\n\n".join(
            f"{'You' if role == 'human' else 'AI'}: {message}"
            for role, message in st.session_state.history
        )
        st.download_button("⬇️ Download Chat", transcript,
                           file_name="career_chat.txt", mime="text/plain")

    st.divider()
    st.info("💡 Mention your class or degree, interests and skills for better advice.")