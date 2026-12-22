"""Streamlit host for the validated Sunstripe Carbon Control V7 game."""
from pathlib import Path

import streamlit as st

st.set_page_config(
    page_title="Sunstripe | Carbon Control",
    layout="wide",
    initial_sidebar_state="collapsed",
)

GAME = Path(__file__).resolve().with_name("index.html")
if not GAME.is_file():
    st.error("Game file not found. Deploy index.html alongside app.py.")
    st.stop()

# The trusted, bundled HTML includes the entire validated JS engine and game UI.
# Embed it as an isolated interactive document, not a sanitized HTML snippet.
st.iframe(GAME, width="stretch", height="content", alt="Carbon Control interactive energy simulation")
