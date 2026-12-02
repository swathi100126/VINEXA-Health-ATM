"""VINEXA kiosk front end.

Screen 01 is the welcome page. Screen 02 is the privacy and consent page.
Shared pieces live in components/. The Groq key check lives in backend/.
"""

import streamlit as st

from components.consent import (
    render_consent,
    render_key_capabilities,
    render_screen_three_placeholder,
)
from components.copy import get_copy
from components.footer import render_footer
from components.header import render_header
from components.state import init_state
from components.styles import inject_styles
from components.welcome import render_welcome

st.set_page_config(
    page_title="VINEXA — Welcome",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_state()
copy = get_copy(str(st.session_state.language))
inject_styles(int(st.session_state.font_step), str(st.session_state.language))

view = str(st.session_state.view)

with st.container(border=True, key="kiosk_shell"):
    render_header(copy)
    if view == "consent":
        render_consent(copy)
        render_footer(copy)
        render_key_capabilities()
    elif view == "screen_03_placeholder":
        render_screen_three_placeholder(copy)
        render_footer(copy)
    else:
        render_welcome(copy)
        render_footer(copy)
