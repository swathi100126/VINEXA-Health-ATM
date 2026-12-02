"""VINEXA Screen 01 — Welcome and language selection.

This file is the front end. It draws the kiosk page from top to bottom.
Shared pieces live in components/. The Groq key check lives in backend/.
"""

import streamlit as st

from components.copy import get_copy
from components.footer import render_footer
from components.header import render_header, render_spec_divider, render_spec_heading
from components.state import init_state
from components.styles import inject_styles
from components.welcome import render_placeholder, render_welcome

st.set_page_config(
    page_title="VINEXA — Welcome",
    page_icon="assets/logo_mark.png",
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_state()
copy = get_copy(str(st.session_state.language))
inject_styles(int(st.session_state.font_step), str(st.session_state.language))

render_spec_heading()
render_spec_divider()

with st.container(border=True, key="kiosk_shell"):
    render_header(copy)
    if st.session_state.view == "screen_02_placeholder":
        render_placeholder(copy)
    else:
        render_welcome(copy)
    render_footer(copy)
