import streamlit as st


def sidebar():
    with st.sidebar:
        st.markdown("## 🎙️ Meeting Assistant")
        st.caption("Recordings to reviewed notes")
        st.divider()
        st.page_link("app.py", label="Review a meeting", icon="📝")
        st.page_link("pages/1_Dashboard.py", label="Dashboard", icon="📊")
