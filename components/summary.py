"""Screen 07: health summary and next steps.

Patient words, sample readings, and the non-diagnosis note stay in
separate cards. No service is called, and no report file is created.
"""

from __future__ import annotations

import html
import io
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

from components.copy import SUMMARY_KEY_CAPABILITIES
from components.state import show_closure, show_execution

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"

_LANGUAGE_NAMES = {
    "en": "English (EN)",
    "te": "Telugu (TE)",
    "hi": "Hindi (HI)",
    "ta": "Tamil (TA)",
    "kn": "Kannada (KN)",
}

_PROGRESS = (
    "Step 1: Intake",
    "Step 2: Triage",
    "Step 3: Camera",
    "Step 4: Vitals",
    "Step 5: Tests",
    "Step 6: Synthesis",
    "Step 7: Report & Next Steps",
)


def render_summary(copy: dict[str, str | list[str]]) -> None:
    """Draw the summary page. The camera stays off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_header(copy)
    left, right = st.columns(2, vertical_alignment="top")
    with left:
        _render_facts(copy)
        _render_interpretation(copy)
    with right:
        _render_findings(copy)
        _render_next(copy)
    _render_bottom(copy)


def render_summary_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 07 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(SUMMARY_KEY_CAPABILITIES)}</p>")


def _render_header(copy: dict[str, str | list[str]]) -> None:
    language = _LANGUAGE_NAMES.get(str(st.session_state.language), "English (EN)")
    brand, title = st.columns([1, 1.4], vertical_alignment="center")
    with brand:
        mark, name = st.columns([0.18, 0.82], vertical_alignment="center")
        with mark:
            st.image(str(LOGO_PATH), width=46, alt="VINEXA")
        with name:
            st.html(
                "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                f"<div class='vx-tag'>{_esc(copy['sum_clinic'])}</div>"
            )
    with title:
        st.html(f"<h2 class='vx-sum-step'>{_esc(copy['sum_step_label'])}</h2>")
    parts: list[str] = []
    for number, label in enumerate(_PROGRESS, start=1):
        state = "is-current" if number == 7 else "is-done"
        marker = "7" if number == 7 else "✓"
        parts.append(
            f"<li class='vx-sum-step {state}'><span>{marker}</span>{_esc(label)}</li>"
        )
    st.html(f"<ol class='vx-sum-steps'>{''.join(parts)}</ol>")
    st.html(
        "<div class='vx-sum-meta'>"
        f"<span>{_esc(copy['sum_session'])}</span>"
        f"<span>{_esc(copy['sum_session_note'])}</span>"
        f"<span>{_esc(copy['sum_site'])}</span>"
        f"<span>{_esc(language)}</span>"
        f"<span>{_esc(copy['sum_clock'])}</span>"
        "</div>"
    )


def _render_facts(copy: dict[str, str | list[str]]) -> None:
    confirmed = _confirmed_transcript()
    if confirmed:
        badge = (
            f"<p class='vx-sum-badge'>{_esc(copy['sum_confirmed_badge'])}</p>"
            f"<h3>{_esc(copy['sum_confirmed_title'])}</h3>"
            f"<p>{_esc(confirmed)}</p>"
        )
    else:
        badge = f"<p class='vx-sum-wait'>{_esc(copy['sum_nothing_confirmed'])}</p>"
    st.html(
        "<section class='vx-sum-card'>"
        f"<h3>{_esc(copy['sum_s1'])}</h3>"
        f"<p class='vx-sum-sample'>{_esc(copy['sum_demo_profile'])}</p>"
        f"<p>{_esc(copy['sum_patient_line'])}</p>"
        f"<p><b>{_esc(copy['sum_complaint_label'])}</b> {_esc(copy['sum_complaint'])}</p>"
        f"<p><b>{_esc(copy['sum_history_label'])}</b> {_esc(copy['sum_history'])}</p>"
        f"{badge}"
        "</section>"
    )


def _render_findings(copy: dict[str, str | list[str]]) -> None:
    rows = "".join(
        _finding_row(copy, label, key)
        for label, key in (
            (str(copy["sum_bp_label"]), "bp"),
            (str(copy["sum_ox_label"]), "spo2"),
            (str(copy["sum_temp_label"]), "temp"),
        )
    )
    st.html(
        "<section class='vx-sum-card'>"
        f"<h3>{_esc(copy['sum_s2'])}</h3>"
        f"<p class='vx-sum-strip'>{_esc(copy['sum_device_strip'])}</p>"
        f"{rows}"
        f"<p class='vx-sum-fine'>{_esc(copy['sum_device_footer'])}</p>"
        "</section>"
    )


def _finding_row(copy: dict[str, str | list[str]], label: str, key: str) -> str:
    slot = _slot(key)
    if slot is None:
        return (
            "<p class='vx-sum-reading'>"
            f"<b>{_esc(label)}</b> {_esc(copy['sum_pending'])}</p>"
        )
    return (
        "<p class='vx-sum-reading'>"
        f"<b>{_esc(label)}</b> {_esc(slot['value'])} {_esc(slot['unit'])}"
        f"<br>{_esc(slot['detail'])}"
        f"<br>Device: {_esc(slot['device_id'])}"
        f"<br><span class='vx-sum-demo'>{_esc(copy['sum_demo_chip'])}</span>"
        f"<br>{_esc(copy['sum_no_time'])}</p>"
    )


def _render_interpretation(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="summary_interpret"):
        st.html(
            f"<h3 class='vx-sum-heading'>{_esc(copy['sum_s3'])}</h3>"
            f"<p class='vx-sum-strip is-alert'>{_esc(copy['sum_ai_strip'])}</p>"
            f"<p class='vx-sum-sample'>{_esc(copy['sum_ai_sample'])}</p>"
        )
        text_col, photo_col = st.columns([1.3, 0.8], vertical_alignment="center")
        with text_col:
            st.html(
                "<div class='vx-sum-ai-copy'>"
                f"<p><b>{_esc(copy['sum_observe_label'])}</b> {_esc(copy['sum_observe'])}</p>"
                f"<p><b>{_esc(copy['sum_safety_label'])}</b> {_esc(copy['sum_safety'])}</p>"
                f"<p class='vx-sum-disclaimer'>{_esc(copy['sum_disclaimer'])}</p>"
                "</div>"
            )
        with photo_col:
            _render_photo(copy)


def _render_photo(copy: dict[str, str | list[str]]) -> None:
    picture = bytes(st.session_state.get("rash_photo_bytes") or b"")
    if _photo_allowed() and picture:
        st.image(io.BytesIO(picture), width="stretch")
        st.html(f"<p class='vx-sum-fine'>{_esc(copy['sum_photo_caption'])}</p>")
        return
    st.html(f"<div class='vx-sum-nophoto'>{_esc(copy['sum_no_photo'])}</div>")


def _render_next(copy: dict[str, str | list[str]]) -> None:
    items = "".join(
        f"<li>{_esc(copy[key])}</li>"
        for key in ("sum_next_1", "sum_next_2", "sum_next_3", "sum_next_4")
    )
    st.html(
        "<section class='vx-sum-card'>"
        f"<h3>{_esc(copy['sum_s4'])}</h3>"
        f"<h4>{_esc(copy['sum_next_kicker'])}</h4>"
        f"<ol class='vx-sum-next'>{items}</ol>"
        f"<p class='vx-sum-sample'>{_esc(copy['sum_next_note'])}</p>"
        "</section>"
    )


def _render_bottom(copy: dict[str, str | list[str]]) -> None:
    st.html(
        "<p class='vx-sum-exit'>"
        f"{_esc(copy['sum_exit'])}<br><b>{_esc(copy['sum_exit_honest'])}</b></p>"
    )
    print_col, qr_col, finish_col, back_col = st.columns(4)
    with print_col:
        components.html(
            "<button type='button' onclick='window.parent.print()' "
            "style='width:100%;min-height:46px;border-radius:12px;"
            "border:1.5px solid #8AA4B8;background:#ffffff;color:#10233F;"
            "font-weight:700;cursor:pointer;'>"
            "PRINT HEALTH REPORT</button>",
            height=56,
        )
        st.html(f"<p class='vx-sum-fine'>{_esc(copy['sum_print_note'])}</p>")
    with qr_col:
        st.button(
            str(copy["sum_qr"]),
            key="summary_qr",
            width="stretch",
            disabled=True,
        )
        st.html(f"<p class='vx-sum-fine'>{_esc(copy['sum_qr_note'])}</p>")
    with finish_col:
        if st.button(str(copy["sum_finish"]), key="summary_finish", width="stretch"):
            show_closure()
            st.rerun()
    with back_col:
        if st.button(str(copy["sum_back"]), key="summary_back", width="stretch"):
            show_execution()
            st.rerun()
def _confirmed_transcript() -> str:
    if not bool(st.session_state.get("transcript_confirmed")):
        return ""
    return str(st.session_state.get("confirmed_transcript") or "").strip()


def _slot(key: str) -> dict[str, str] | None:
    slots = st.session_state.get("execution_slots") or {}
    slot = slots.get(key) or {}
    if slot.get("status") != "demo":
        return None
    if not str(slot.get("value") or "").strip():
        return None
    return slot


def _photo_allowed() -> bool:
    if "photo_authorized" in st.session_state:
        return bool(st.session_state.photo_authorized)
    return bool(st.session_state.get("photo_authorized_saved", False))


def _esc(value: object) -> str:
    return html.escape(str(value))
