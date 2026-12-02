"""Screen 02: privacy notice and explicit patient consent.

The mandatory checkbox gates Continue. Photography is a separate choice.
This screen never turns the camera on and never stores a patient record.
"""

from __future__ import annotations

import html

import streamlit as st

from components.copy import KEY_CAPABILITIES
from components.state import show_consent, show_intake, show_welcome

_STEPS = (
    "Language & Welcome",
    "Privacy Notice & Consent",
    "Symptom Intake",
    "Rash Camera",
    "Connected Vitals",
    "Clinical Synthesis",
    "Doctor Review",
)


def render_consent(copy: dict[str, str | list[str]]) -> None:
    """Draw the notice, the two choices, and the consent status."""
    st.session_state.camera_enabled = False
    _render_steps()
    st.html(
        "<h2 class='vx-consent-title'>PRIVACY NOTICE &amp; PATIENT CONSENT</h2>"
        f"<p class='vx-consent-intro'>{_esc(copy['consent_intro'])}</p>"
    )
    points = copy["consent_points"]
    items = ""
    if isinstance(points, list):
        items = "".join(f"<li>{_esc(point)}</li>" for point in points)
    st.html(
        "<section class='vx-consent-card'>"
        "<h3 class='vx-consent-card-title'>"
        f"{_esc(copy['consent_card_title'])}</h3>"
        f"<p class='vx-consent-sub'>{_esc(copy['consent_card_subtitle'])}</p>"
        f"<ul class='vx-consent-list'>{items}</ul>"
        "</section>"
    )
    st.html(f"<h3 class='vx-consent-auth'>{_esc(copy['consent_auth_heading'])}</h3>")
    _restore_consent_widgets()
    # One form, so Chrome sends the checkbox and Continue together.
    with st.form("consent_form", border=False, clear_on_submit=False):
        required_col, photo_col = st.columns(2, vertical_alignment="top")
        with required_col:
            st.checkbox(str(copy["consent_required_label"]), key="consent_ack")
        with photo_col:
            st.checkbox(str(copy["consent_photo_label"]), key="photo_authorized")
        st.session_state.camera_enabled = False
        _render_status(copy)
        st.html(f"<p class='vx-consent-notice'>{_esc(copy['consent_notice'])}</p>")
        back_col, continue_col = st.columns([1, 1], vertical_alignment="center")
        with back_col:
            go_back = st.form_submit_button(
                str(copy["consent_back"]),
                key="consent_back",
                width="content",
            )
        with continue_col:
            go_next = st.form_submit_button(
                f"{copy['consent_continue']}  →",
                key="consent_continue",
                width="stretch",
                type="primary",
            )
    st.session_state.consent_ack_saved = bool(st.session_state.consent_ack)
    st.session_state.photo_authorized_saved = bool(st.session_state.photo_authorized)
    st.session_state.camera_enabled = False
    if go_back:
        show_welcome()
        st.rerun()
    if go_next and bool(st.session_state.consent_ack):
        show_intake()
        st.rerun()


def render_screen_three_placeholder(copy: dict[str, str | list[str]]) -> None:
    """Temporary stop after consent. Screen 03 is not built."""
    st.session_state.camera_enabled = False
    st.html(
        "<div class='vx-placeholder'>"
        f"<h2>{_esc(copy['screen3_title'])}</h2>"
        f"<p>{_esc(copy['screen3_body'])}</p>"
        "</div>"
    )
    if st.button(str(copy["screen3_back"]), key="back_to_consent", type="primary"):
        show_consent()
        st.rerun()


def render_key_capabilities() -> None:
    """English capability line from the design page, at the bottom of the border."""
    st.html(f"<p class='vx-keycaps'>{_esc(KEY_CAPABILITIES)}</p>")


def _restore_consent_widgets() -> None:
    """Put the saved choices back if the page was left and the boxes were dropped."""
    if "consent_ack" not in st.session_state:
        st.session_state.consent_ack = bool(st.session_state.consent_ack_saved)
    if "photo_authorized" not in st.session_state:
        st.session_state.photo_authorized = bool(st.session_state.photo_authorized_saved)


def _render_steps() -> None:
    parts: list[str] = []
    for number, label in enumerate(_STEPS, start=1):
        state = "is-done" if number == 1 else "is-current" if number == 2 else "is-later"
        parts.append(
            f"<li class='vx-step {state}'><span>{number}</span>{_esc(label)}</li>"
        )
    st.html(f"<ol class='vx-steps'>{''.join(parts)}</ol>")


def _render_status(copy: dict[str, str | list[str]]) -> None:
    title = str(copy["consent_status_title"])
    if not bool(st.session_state.consent_ack):
        st.warning(str(copy["status_need"]), title=title)
    elif bool(st.session_state.photo_authorized):
        st.success(str(copy["status_photo"]), title=title)
    else:
        st.info(str(copy["status_no_photo"]), title=title)


def _esc(value: object) -> str:
    return html.escape(str(value))
