"""VINEXA kiosk front end.

Screen 01 is the welcome page. Screen 02 is the privacy and consent page.
Screen 03 is the voice symptom intake page.
Screen 04 is the rash camera page.
Screen 05 is the demonstration safety triage page.
Screen 06 is the demonstration test execution page.
Screen 07 is the health summary page.
Screen 08 is the session closure page.
Screen 09 is the unusable-photo and offline-analyzer fallback page.
Screen 10 is the clinician review workspace.
Screen 11 is the administration and audit dashboard.
Screen 12 is the RMP login page.
Screen 13 is the RMP case triage queue.
Screen 14 is the RMP source history and lab provenance page.
Shared pieces live in components/. The Groq key check lives in backend/.
"""

import streamlit as st

from components.admin import render_admin, render_admin_key_capabilities
from components.rmp_login import render_rmp_login, render_rmp_login_key_capabilities
from components.rmp_queue import render_rmp_queue, render_rmp_queue_key_capabilities
from components.rmp_source import render_rmp_source, render_rmp_source_key_capabilities
from components.camera import (
    render_camera,
    render_camera_key_capabilities,
)
from components.clinician import render_clinician, render_clinician_key_capabilities
from components.closure import render_closure, render_closure_key_capabilities
from components.consent import (
    render_consent,
    render_key_capabilities,
    render_screen_three_placeholder,
)
from components.copy import get_copy
from components.execution import (
    render_execution,
    render_execution_key_capabilities,
    render_screen_seven_placeholder,
)
from components.fallback import render_fallback, render_fallback_key_capabilities
from components.footer import render_footer
from components.header import render_header, render_spec_divider, render_spec_heading
from components.summary import render_summary, render_summary_key_capabilities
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
requested = st.query_params.get("view")
if isinstance(requested, list):
    requested = requested[0] if requested else ""
if str(requested) in {"fallback", "clinician", "admin", "rmp", "rmp_queue", "rmp_source"}:
    st.session_state.view = str(requested)
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    del st.query_params["view"]

copy = get_copy(str(st.session_state.language))
inject_styles(int(st.session_state.font_step), str(st.session_state.language))

view = str(st.session_state.view)
if view == "rmp_source":
    render_spec_heading(
        "SCREEN 14 OF 16 • DOCTOR LOGIN & RMP FLOW (3 OF 5)",
        "Source History, Transcript Provenance & Validated Lab Findings",
        "FR-035 • FR-011 • FR-020",
        "Raw Payload & Transcript Traceability",
    )
    render_spec_divider()
elif view == "rmp_queue":
    render_spec_heading(
        "SCREEN 13 OF 16 • DOCTOR LOGIN & RMP FLOW (2 OF 5)",
        "RMP Case Triage & Priority Review Queue",
        "FR-034 • FR-037",
        "Urgency Filtering & Case Routing",
    )
    render_spec_divider()
elif view == "rmp":
    render_spec_heading(
        "SCREEN 12 OF 16 • DOCTOR LOGIN & RMP FLOW (1 OF 5)",
        "RMP Login & OIDC Authentication",
        "FR-033 • FR-038 • SEC-03",
        "SSO, Medical Council ID & 2FA",
    )
    render_spec_divider()
elif view == "admin":
    render_spec_heading(
        "SCREEN 11 OF 16 • ADMINISTRATION & SECURITY",
        "Admin, Operations & Security Audit Dashboard",
        "FR-038–FR-044 • SEC-01–07 • OPS-01–05",
        "Fleet Telemetry, Backups & Immutable Audit",
    )
    render_spec_divider()
elif view == "clinician":
    render_spec_heading(
        "SCREEN 10 OF 16 • CLINICIAN WORKSPACE",
        "Clinician Portal — Full Blood Panel & Photo Adjudication",
        "FR-033–FR-037 • FR-049",
        "Authenticated RMP Review & Referral",
    )
    render_spec_divider()
elif view == "fallback":
    render_spec_heading(
        "SCREEN 09 OF 16 • EXCEPTION & RESILIENCE HANDLING",
        "Unusable Photo & Device Offline / Manual Entry Fallback",
        "FR-023 • FR-042 • FR-050",
        "Safe Abstention & Labelled Manual Capture",
    )
    render_spec_divider()

with st.container(border=True, key="kiosk_shell"):
    if view == "rmp_source":
        render_rmp_source(copy)
        render_rmp_source_key_capabilities()
    elif view == "rmp_queue":
        render_rmp_queue(copy)
        render_rmp_queue_key_capabilities()
    elif view == "rmp":
        render_rmp_login(copy)
        render_rmp_login_key_capabilities()
    elif view == "admin":
        render_admin(copy)
        render_admin_key_capabilities()
    elif view == "clinician":
        render_clinician(copy)
        render_clinician_key_capabilities()
    elif view == "fallback":
        render_fallback(copy)
        render_fallback_key_capabilities()
    elif view == "camera":
        render_camera(copy)
        render_camera_key_capabilities()
    elif view == "triage":
        render_triage(copy)
        render_triage_key_capabilities()
    elif view == "execution":
        render_execution(copy)
        render_execution_key_capabilities()
    elif view == "summary":
        render_summary(copy)
        render_summary_key_capabilities()
    elif view == "closure":
        render_closure(copy)
        render_closure_key_capabilities()
    elif view == "screen_07_placeholder":
        render_screen_seven_placeholder(copy)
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
