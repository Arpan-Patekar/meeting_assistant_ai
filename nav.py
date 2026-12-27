import streamlit as st


def sidebar():
    st.markdown("""<style>
    [data-testid="stSidebarHeader"] {height: 2.5rem; padding-bottom: 0; margin-bottom: 0;}
    [data-testid="stSidebarUserContent"] {padding-top: 0;}
    [data-testid="stSidebar"] hr {margin: 0.5rem 0 1rem;}
    </style>""", unsafe_allow_html=True)
    with st.sidebar:
        st.markdown("## 🎙️ Meeting Assistant")
        st.caption("Recordings to reviewed notes")
        st.divider()
        st.page_link("app.py", label="Review a meeting", icon="📝")
        st.page_link("pages/1_Dashboard.py", label="Dashboard", icon="📊")
