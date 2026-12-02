"""VINEXA kiosk front end.

Screen 01 is the welcome page. Screen 02 is the privacy and consent page.
Screen 03 is the voice symptom intake page.
Screen 04 is the rash camera page.
Screen 05 is the demonstration safety triage page.
Shared pieces live in components/. The Groq key check lives in backend/.
"""

import streamlit as st

from components.camera import (
    render_camera,
    render_camera_key_capabilities,
)
from components.consent import (
    render_consent,
    render_key_capabilities,
    render_screen_three_placeholder,
)
from components.copy import get_copy
from components.footer import render_footer
from components.header import render_header, render_spec_divider, render_spec_heading
from components.intake import (
    render_intake,
    render_intake_key_capabilities,
    render_screen_four_placeholder,
)
from components.state import init_state
from components.styles import inject_styles
from components.triage import (
    render_screen_six_placeholder,
    render_triage,
    render_triage_key_capabilities,
)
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
if view == "triage":
    render_spec_heading(
        kicker="SCREEN 05 OF 16 • PATIENT KIOSK JOURNEY",
        title="Safety Triage & Permitted Point-of-Care Blood & Vitals Test Plan",
        badge="FR-012–FR-015 • FR-048",
        name="Deterministic Rules & Test Eligibility",
    )
    render_spec_divider()
elif view == "camera":
    render_spec_heading(
        kicker="SCREEN 04 OF 16 • PATIENT KIOSK JOURNEY",
        title="Rash Camera Capture & Preview",
        badge="FR-045 • FR-046 • FR-050",
        name="Visual Assessment Capture",
    )
    render_spec_divider()
elif view in {"intake", "screen_04_placeholder"}:
    render_spec_heading(
        kicker="SCREEN 03 OF 16 • PATIENT KIOSK JOURNEY",
        title="Voice Symptom Intake & Transcript Confirmation",
        badge="FR-004 • FR-005 • FR-007–FR-011",
        name="Multilingual Speech & Structured History",
    )
    render_spec_divider()

with st.container(border=True, key="kiosk_shell"):
    if view == "camera":
        render_camera(copy)
        render_camera_key_capabilities()
    elif view == "triage":
        render_triage(copy)
        render_triage_key_capabilities()
    elif view == "screen_06_placeholder":
        render_screen_six_placeholder(copy)
    elif view == "intake":
        render_intake(copy)
        render_intake_key_capabilities()
    elif view == "screen_04_placeholder":
        render_screen_four_placeholder(copy)
    elif view == "consent":
        render_header(copy)
        render_consent(copy)
        render_footer(copy)
        render_key_capabilities()
    elif view == "screen_03_placeholder":
        render_header(copy)
        render_screen_three_placeholder(copy)
        render_footer(copy)
    else:
        render_header(copy)
        render_welcome(copy)
        render_footer(copy)
