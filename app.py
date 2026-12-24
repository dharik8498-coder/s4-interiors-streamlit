"""Display the original S4 Interiors draft without modifying its HTML."""

from pathlib import Path

import streamlit as st

PAGE = Path(__file__).resolve().with_name("S4-Interiors-English.html")

st.set_page_config(page_title="S4 Interiors | Hyderabad", layout="wide")

# Keep the HTML document in its own viewport for native scrolling and dialogs.
st.html("""
<style>
    [data-testid="stHeader"] { display: none; }
    [data-testid="stMainBlockContainer"] {
        max-width: none;
        padding: 0;
        margin: 0;
    }
    [data-testid="stMain"] iframe[title="S4 Interiors website"] {
        display: block;
        width: 100%;
        height: 100vh;
        height: 100dvh;
        border: 0;
    }
</style>
""")

# Only load the trusted, bundled document. Never accept an uploaded file here.
st.iframe(PAGE, width="stretch", height="stretch", alt="S4 Interiors website")
