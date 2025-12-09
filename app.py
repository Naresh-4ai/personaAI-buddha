import streamlit as st
from brain import buddha_reply

st.set_page_config(page_title="Buddha Persona Chat", page_icon="🪷")

st.title("🪷 Buddha Persona Chat")
st.caption("Gentle guidance in simple words.")

if "history" not in st.session_state:
    st.session_state.history = []

# Render chat history
for m in st.session_state.history:
    role = m.get("role", "assistant")
    avatar = "🧘" if role == "assistant" else "🙂"
    with st.chat_message("assistant" if role == "assistant" else "user", avatar=avatar):
        st.markdown(m.get("content", ""))

# Input prompt
if prompt := st.chat_input("Ask gently…"):
    with st.chat_message("user", avatar="🙂"):
        st.markdown(prompt)

    reply, st.session_state.history = buddha_reply(
        user_text=prompt,
        history=st.session_state.history
    )

    with st.chat_message("assistant", avatar="🧘"):
        st.markdown(reply)
