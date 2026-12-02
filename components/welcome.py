"""The two-column welcome area: doctor on the left, start card on the right."""

from __future__ import annotations

import base64
from pathlib import Path

import streamlit as st

from components.copy import LANGUAGES
from components.state import set_language, show_placeholder, show_welcome

DOCTOR_PATH = Path(__file__).resolve().parent.parent / "assets" / "doctor_avatar.png"


def render_welcome(copy: dict[str, str | list[str]]) -> None:
    """Show the doctor, the language pills, and the start button."""
    left, right = st.columns([1.02, 1], vertical_alignment="top")

    with left:
        _render_doctor(str(copy["speech"]), str(copy["avatar_alt"]))

    with right:
        with st.container(border=True, key="start_card"):
            st.html(
                "<div class='vx-kicker'>"
                f"{_esc(copy['get_started'])}</div>"
                f"<h1 class='vx-title'>{_esc(copy['welcome_title'])}</h1>"
                f"<p class='vx-lead'>{_esc(copy['welcome_subtitle'])}</p>"
                f"<p class='vx-points'>{_esc(copy['welcome_points'])}</p>"
                "<hr class='vx-rule'>"
                f"<div class='vx-lang-label'>{_esc(copy['language_heading'])}</div>"
            )
            _language_row(LANGUAGES[:3])
            _language_row(LANGUAGES[3:])
            st.write("")
            if st.button(
                f"{copy['start']}  →",
                key="start_checkup",
                width="stretch",
                type="primary",
            ):
                show_placeholder()
                st.rerun()
            st.html(f"<p class='vx-time'>{_esc(copy['time_note'])}</p>")


def render_placeholder(copy: dict[str, str | list[str]]) -> None:
    """Temporary page after START CHECKUP. Screen 02 is not built."""
    st.html(
        "<div class='vx-placeholder'>"
        f"<h2>{_esc(copy['placeholder_title'])}</h2>"
        f"<p>{_esc(copy['placeholder_body'])}</p>"
        "</div>"
    )
    if st.button(str(copy["back"]), key="back_welcome", type="primary"):
        show_welcome()
        st.rerun()


def _language_row(options: list[tuple[str, str, str]]) -> None:
    selected = str(st.session_state.language)
    with st.container(horizontal=True, vertical_alignment="center", gap="small"):
        for code, label, flag in options:
            mark = " :material/check_circle:" if code == selected else ""
            if st.button(f"{flag} {label}{mark}", key=f"lang_{code}"):
                set_language(code)
                st.rerun()


def _render_doctor(speech: str, alt_text: str) -> None:
    encoded = base64.b64encode(DOCTOR_PATH.read_bytes()).decode("ascii")
    safe_speech = _esc(speech)
    safe_alt = _esc(alt_text)
    st.html(
        "<div class='vx-bubble-wrap vx-doctor'>"
        f"<img alt='{safe_alt}' src='data:image/png;base64,{encoded}'>"
        f"<div class='vx-bubble'>{safe_speech}</div>"
        "</div>"
    )


def _esc(value: object) -> str:
    import html

    return html.escape(str(value))
