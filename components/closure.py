"""Screen 08: thank you and session closure.

Opening this page clears the visit from browser memory. Nothing is sent,
saved to a file, or notified. Return to Home opens Screen 01.
Continue opens Screen 09, the unusable-photo and offline-device fallback.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import CLOSURE_KEY_CAPABILITIES
from components.state import request_session_cancel, show_fallback

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"
DOCTOR_PATH = Path(__file__).resolve().parent.parent / "assets" / "doctor_avatar.png"

_LANGUAGE_NAMES = {
    "en": "English (EN)",
    "te": "Telugu (TE)",
    "hi": "Hindi (HI)",
    "ta": "Tamil (TA)",
    "kn": "Kannada (KN)",
}

_DONE = (
    "1. Intake",
    "2. Triage",
    "3. Camera",
    "4. Vitals",
    "5. Tests",
    "6. Synthesis",
    "7. Report",
)


def render_closure(copy: dict[str, str | list[str]]) -> None:
    """Draw the closing page. The camera stays off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_header(copy)
    _render_thanks(copy)
    _render_privacy(copy)
    _render_cards(copy)
    _render_actions(copy)
    _render_footer(copy)


def render_closure_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 08 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(CLOSURE_KEY_CAPABILITIES)}</p>")


def _render_header(copy: dict[str, str | list[str]]) -> None:
    language = _LANGUAGE_NAMES.get(str(st.session_state.language), "English (EN)")
    brand, meta = st.columns([1.1, 1], vertical_alignment="center")
    with brand:
        mark, name = st.columns([0.18, 0.82], vertical_alignment="center")
        with mark:
            st.image(str(LOGO_PATH), width=46, alt="VINEXA")
        with name:
            st.html(
                "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                f"<div class='vx-tag'>{_esc(copy['close_kicker'])}</div>"
                f"<div class='vx-tag'>{_esc(copy['close_clinic'])}</div>"
            )
    with meta:
        st.html(
            "<div class='vx-close-meta'>"
            f"<div class='vx-close-screen'>{_esc(copy['close_title'])}</div>"
            f"<span>{_esc(copy['close_session'])}</span>"
            f"<span>{_esc(copy['close_session_note'])}</span>"
            f"<span>{_esc(copy['close_clock'])}</span>"
            f"<span>{_esc(copy['close_site'])}</span>"
            f"<span>{_esc(language)}</span>"
            "</div>"
        )


def _render_thanks(copy: dict[str, str | list[str]]) -> None:
    _left, mid, _right = st.columns([1.3, 1, 1.3])
    with mid:
        st.image(str(DOCTOR_PATH), width=160)
    st.html(
        f"<h2 class='vx-close-thanks'>{_esc(copy['close_thanks'])}</h2>"
        f"<p class='vx-close-sub'>{_esc(copy['close_subtitle'])}</p>"
    )


def _render_privacy(copy: dict[str, str | list[str]]) -> None:
    st.html(
        "<section class='vx-close-privacy'>"
        "<span class='vx-close-check'>✓</span>"
        "<div>"
        f"<h3>{_esc(copy['close_privacy_title'])}</h3>"
        f"<p>{_esc(copy['close_privacy_body'])}</p>"
        "</div></section>"
    )


def _render_cards(copy: dict[str, str | list[str]]) -> None:
    cards = (
        ("close_card_report", "close_card_report_status", "close_card_report_body", _ICON_DOC),
        ("close_card_vitals", "close_card_vitals_status", "close_card_vitals_body", _ICON_HEART),
        ("close_card_rmp", "close_card_rmp_status", "close_card_rmp_body", _ICON_DOCTOR),
    )
    blocks = "".join(
        "<article class='vx-close-card'>"
        f"{icon}"
        f"<h3>{_esc(copy[title])}</h3>"
        f"<b>{_esc(copy[status])}</b>"
        f"<p>{_esc(copy[body])}</p>"
        "</article>"
        for title, status, body, icon in cards
    )
    st.html(f"<div class='vx-close-cards'>{blocks}</div>")


def _render_actions(copy: dict[str, str | list[str]]) -> None:
    home_col, next_col, print_col = st.columns([1.15, 1.2, 1])
    with home_col:
        if st.button(
            f":material/home: {copy['close_home']}",
            key="closure_home",
            width="stretch",
            type="primary",
        ):
            request_session_cancel()
            st.rerun()
        st.html(
            "<p class='vx-close-timer'>"
            f"{_esc(copy['close_timer'])}<br>"
            f"<b>{_esc(copy['close_timer_honest'])}</b></p>"
        )
    with next_col:
        if st.button(
            str(copy["close_next"]),
            key="closure_next",
            width="stretch",
        ):
            show_fallback()
            st.rerun()
        st.html(
            f"<p class='vx-close-timer'>{_esc(copy['close_next_note'])}</p>"
        )
    with print_col:
        # The print control lives in an iframe, so it cannot change the page by
        # itself. After the browser print window closes, it presses the hidden
        # button below, and that button opens Screen 09.
        st.iframe(
            "<button type='button' onclick=\""
            "var w=window.parent;var sent=false;"
            "function go(){if(sent)return;sent=true;"
            "w.removeEventListener('afterprint',go);"
            "var b=w.document.querySelector('.st-key-closure_after_print button');"
            "if(b)b.click();}"
            "w.addEventListener('afterprint',go);w.print();\" "
            "style='width:100%;min-height:46px;border-radius:12px;"
            "border:1.5px solid #8AA4B8;background:#ffffff;color:#10233F;"
            "font-weight:700;cursor:pointer;'>"
            "Print Receipt / Summary</button>",
            height=56,
            alt="Print receipt or summary",
        )
        if st.button("Open Screen 09", key="closure_after_print"):
            show_fallback()
            st.rerun()
        st.html(f"<p class='vx-close-timer'>{_esc(copy['close_print_note'])}</p>")


def _render_footer(copy: dict[str, str | list[str]]) -> None:
    steps = "".join(
        f"<li class='is-done'><span>✓</span>{_esc(label)}</li>" for label in _DONE
    )
    steps += (
        "<li class='is-closed'><span>✓</span>"
        f"{_esc(copy['close_closed'])}</li>"
    )
    st.html(
        f"<p class='vx-close-foot'>{_esc(copy['close_footer'])}</p>"
        f"<ol class='vx-close-steps'>{steps}</ol>"
    )


def _esc(value: object) -> str:
    return html.escape(str(value))


_ICON_DOC = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <path d="M7 3h7l5 5v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
  <path d="M14 3v5h5M8 13h8M8 17h6" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
</svg>
"""

_ICON_HEART = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <path d="M12 20s-7-4.4-7-9a4 4 0 0 1 7-2 4 4 0 0 1 7 2c0 4.6-7 9-7 9z" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
</svg>
"""

_ICON_DOCTOR = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <circle cx="12" cy="8" r="3" fill="none" stroke="#1B8FD0" stroke-width="1.6"/>
  <path d="M6 19c1.2-3 3.2-4.5 6-4.5S16.8 16 18 19" fill="none" stroke="#1B8FD0" stroke-width="1.6" stroke-linecap="round"/>
</svg>
"""
