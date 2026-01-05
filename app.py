"""Streamlit UI (minimal) for local development.
Run: streamlit run app.py
"""
import streamlit as st
from agent import ReActAgent

st.set_page_config(page_title="E‑commerce Support Agent")

agent = ReActAgent()

st.title("🛍️ E‑commerce Customer Support Agent")

if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_input("Ask a question about your order, products, or returns:")
if st.button("Send") and query:
    st.session_state.history.append({"user": query})
    res = agent.handle_message("U-1", query)
    st.session_state.history.append({"agent": res.get("reply")})

for turn in st.session_state.history:
    if "user" in turn:
        st.write(f"**You:** {turn['user']}")
    else:
        st.write(f"**Agent:** {turn['agent']}")
