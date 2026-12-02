"""Screen 05: demonstration safety triage and permitted test plan.

The banner, profile, and device cards are fixed sample text. They are not
a clinical clearance, and no instrument is connected or read.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import TRIAGE_KEY_CAPABILITIES
from components.header import open_operator_help
from components.state import (
    request_session_cancel,
    show_intake,
    show_screen_six_placeholder,
    show_triage,
)

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"

_LANGUAGE_NAMES = {
    "en": "English (ENG)",
    "te": "Telugu (TEL)",
    "hi": "Hindi (HIN)",
    "ta": "Tamil (TAM)",
    "kn": "Kannada (KAN)",
}

_STEPS = (
    "Language & Consent",
    "Symptom Intake",
    "History Review",
    "Rash Camera",
    "Safety Triage & Test Plan",
    "Guided Tests",
    "Report & Doctor Review",
)


def render_triage(copy: dict[str, str | list[str]]) -> None:
    """Draw the safety triage page. No camera and no device reading."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_top(copy)
    _render_steps()
    _render_banner(copy)
    left, right = st.columns([0.9, 1.25], vertical_alignment="top")
    with left:
        _render_profile(copy)
    with right:
        _render_tests(copy)
    _render_bottom(copy)


def render_triage_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 05 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(TRIAGE_KEY_CAPABILITIES)}</p>")


def render_screen_six_placeholder(copy: dict[str, str | list[str]]) -> None:
    """Temporary stop. Screen 06 is not built. No test is started."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    st.html(
        "<div class='vx-placeholder'>"
        f"<h2>{_esc(copy['screen6_title'])}</h2>"
        f"<p>{_esc(copy['screen6_body'])}</p>"
        "</div>"
    )
    if st.button(str(copy["screen6_back"]), key="screen6_back", type="primary"):
        show_triage()
        st.rerun()


def _render_top(copy: dict[str, str | list[str]]) -> None:
    language = _LANGUAGE_NAMES.get(str(st.session_state.language), "English (ENG)")
    brand, meta = st.columns([1.05, 1.35], vertical_alignment="center")
    with brand:
        mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
        with mark:
            st.image(str(LOGO_PATH), width=48, alt="VINEXA")
        with name:
            st.html(
                "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                f"<div class='vx-tag'>{_esc(copy['triage_kicker'])}</div>"
                f"<div class='vx-tag'>{_esc(copy['triage_clinic'])}</div>"
            )
    with meta:
        st.html(
            "<div class='vx-triage-meta'>"
            f"<span>{_esc(copy['triage_session'])}</span>"
            f"<span>{_esc(copy['triage_site'])}</span>"
            "</div>"
        )
        with st.container(horizontal=True, vertical_alignment="center", gap="small"):
            st.html(
                "<span class='vx-triage-lang'>"
                f"{_GLOBE}{_esc(language)}</span>"
            )
            if st.button(
                ":material/help:",
                key="triage_help",
                help=str(copy["triage_help"]),
            ):
                open_operator_help(copy)
            st.html(
                f"<span class='vx-triage-battery' title='{_esc(copy['triage_battery'])}'>"
                f"{_BATTERY}</span>"
            )


def _render_steps() -> None:
    parts: list[str] = []
    for number, label in enumerate(_STEPS, start=1):
        if number < 5:
            state = "is-done"
            marker = "✓"
        elif number == 5:
            state = "is-current"
            marker = "5"
        else:
            state = "is-later"
            marker = str(number)
        parts.append(
            f"<li class='vx-triage-step {state}'>"
            f"<span>{marker}</span>{_esc(label)}</li>"
        )
    st.html(f"<ol class='vx-triage-steps'>{''.join(parts)}</ol>")


def _render_banner(copy: dict[str, str | list[str]]) -> None:
    st.html(
        "<section class='vx-triage-banner'>"
        f"<div class='vx-triage-shield'>{_SHIELD}</div>"
        "<div class='vx-triage-banner-copy'>"
        f"<h2>{_esc(copy['triage_banner_title'])}</h2>"
        f"<p>{_esc(copy['triage_banner_body'])}</p>"
        f"<span class='vx-triage-demo'>{_esc(copy['triage_demo_chip'])}</span>"
        "</div>"
        f"<span class='vx-triage-protocol'>{_esc(copy['triage_protocol'])}</span>"
        "</section>"
    )


def _render_profile(copy: dict[str, str | list[str]]) -> None:
    checks = (
        (str(copy["triage_check_1"]), str(copy["triage_check_1_status"])),
        (str(copy["triage_check_2"]), str(copy["triage_check_2_status"])),
        (str(copy["triage_check_3"]), str(copy["triage_check_3_status"])),
        (str(copy["triage_check_4"]), str(copy["triage_check_4_status"])),
        (str(copy["triage_check_5"]), str(copy["triage_check_5_status"])),
    )
    rows = "".join(
        "<li><i>✓</i>"
        f"<span>{_esc(label)} <b>{_esc(status)}</b></span></li>"
        for label, status in checks
    )
    st.html(
        "<section class='vx-triage-card'>"
        f"<h3>{_esc(copy['triage_profile_title'])}</h3>"
        "<p class='vx-triage-patient'>"
        f"<b>{_esc(copy['triage_patient_label'])}</b> {_esc(copy['triage_patient_name'])}"
        f"<br>{_esc(copy['triage_patient_demo'])}"
        f"<br><b>{_esc(copy['triage_complaint_label'])}</b> {_esc(copy['triage_complaint'])}"
        "</p>"
        f"<p class='vx-triage-sample'>{_esc(copy['triage_sample_note'])}</p>"
        f"<h4>{_esc(copy['triage_checks_title'])}</h4>"
        f"<ul class='vx-triage-checks'>{rows}</ul>"
        f"<p class='vx-triage-pathway'>{_esc(copy['triage_pathway'])}</p>"
        "</section>"
    )


def _render_tests(copy: dict[str, str | list[str]]) -> None:
    cards = (
        (_ICON_BP, "triage_test_1_title", "triage_test_1_protocol", "triage_test_1_prep", "triage_test_1_device"),
        (_ICON_OX, "triage_test_2_title", "triage_test_2_protocol", "triage_test_2_prep", "triage_test_2_device"),
        (_ICON_TEMP, "triage_test_3_title", "triage_test_3_protocol", "triage_test_3_prep", "triage_test_3_device"),
    )
    blocks = []
    for icon, title, protocol, prep, device in cards:
        blocks.append(
            "<article class='vx-triage-test'>"
            f"<div class='vx-triage-icon'>{icon}</div>"
            "<div>"
            f"<h4>{_esc(copy[title])}</h4>"
            f"<p>{_esc(copy[protocol])}</p>"
            f"<p>{_esc(copy[prep])}</p>"
            "<p class='vx-triage-device'>"
            f"<b class='vx-triage-demo-pill'>{_esc(copy['triage_status_demo'])}</b> "
            f"{_esc(copy[device])}"
            f"<br>{_esc(copy['triage_not_connected'])}</p>"
            "</div></article>"
        )
    st.html(
        "<section class='vx-triage-card'>"
        f"<h3>{_esc(copy['triage_tests_title'])}</h3>"
        f"<p class='vx-triage-intro'>{_esc(copy['triage_tests_intro'])}</p>"
        f"<p class='vx-triage-sample'>{_esc(copy['triage_tests_demo'])}</p>"
        f"{''.join(blocks)}"
        "</section>"
    )


def _render_bottom(copy: dict[str, str | list[str]]) -> None:
    actions, note, start = st.columns([1.15, 1.2, 0.95], vertical_alignment="center")
    with actions:
        back_col, cancel_col = st.columns(2)
        with back_col:
            if st.button(str(copy["triage_back"]), key="triage_back", width="stretch"):
                show_intake()
                st.rerun()
        with cancel_col:
            if st.button(str(copy["triage_cancel"]), key="triage_cancel", width="stretch"):
                request_session_cancel()
                st.rerun()
    with note:
        st.html(
            "<p class='vx-triage-note'>"
            f"{_esc(copy['triage_store_note'])}"
            f"<br><b>{_esc(copy['triage_store_honest'])}</b></p>"
        )
    with start:
        if st.button(str(copy["triage_start"]), key="triage_start", width="stretch", type="primary"):
            show_screen_six_placeholder()
            st.rerun()
        st.html(f"<p class='vx-triage-estimate'>{_esc(copy['triage_estimate'])}</p>")


def _esc(value: object) -> str:
    return html.escape(str(value))


_GLOBE = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <circle cx="12" cy="12" r="8" fill="none" stroke="currentColor" stroke-width="1.6"/>
  <path d="M4 12h16M12 4c2.2 2.4 2.2 13.6 0 16M12 4c-2.2 2.4-2.2 13.6 0 16" fill="none" stroke="currentColor" stroke-width="1.4"/>
</svg>
"""

_BATTERY = """
<svg viewBox="0 0 28 16" aria-hidden="true">
  <rect x="1" y="2" width="22" height="12" rx="2" fill="none" stroke="#5E7388" stroke-width="1.6"/>
  <rect x="24" y="5.5" width="2.2" height="5" rx="0.6" fill="#5E7388"/>
  <rect x="3.2" y="4.2" width="8" height="7.6" rx="1" fill="#8AA0B4"/>
</svg>
"""

_SHIELD = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <path d="M12 3l7 3v6c0 4.2-2.8 7.2-7 9-4.2-1.8-7-4.8-7-9V6l7-3z" fill="none" stroke="#ffffff" stroke-width="1.6"/>
  <path d="M8.5 12.2l2.2 2.2 4.8-5" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
</svg>
"""

_ICON_BP = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <rect x="7" y="3" width="10" height="14" rx="5" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
  <path d="M9 21h6M12 17v4" fill="none" stroke="#1B8FD0" stroke-width="1.6" stroke-linecap="round"/>
</svg>
"""

_ICON_OX = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <rect x="8" y="3" width="8" height="14" rx="3" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
  <path d="M10 8h4M12 17v4" fill="none" stroke="#1B8FD0" stroke-width="1.6" stroke-linecap="round"/>
</svg>
"""

_ICON_TEMP = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <path d="M10 13V6a2 2 0 1 1 4 0v7a3.5 3.5 0 1 1-4 0z" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
  <circle cx="12" cy="16.5" r="1.2" fill="#1B8FD0"/>
</svg>
"""
