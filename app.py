from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="A Little Love Quest",
    page_icon="❤️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit's default chrome so the game presentation remains immersive.
st.markdown(
    """
    <style>
    #MainMenu, footer, header { visibility: hidden; }
    .block-container {
        max-width: 100%;
        padding: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

html_path = Path(__file__).with_name("index.html")
st.components.v1.html(html_path.read_text(encoding="utf-8"), height=900, scrolling=True)
