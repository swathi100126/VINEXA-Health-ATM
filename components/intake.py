"""Screen 03: voice symptom intake and transcript confirmation.

The microphone is never opened. Stop inserts one labelled demonstration
sentence, and only when the transcript box is still empty. The symptom
pills are a fixed table for that sentence. Edits do not change them.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import DEMO_TRANSCRIPT, INTAKE_KEY_CAPABILITIES
from components.footer import open_emergency
from components.state import (
    show_consent,
    show_intake,
    show_camera,
    show_welcome,
)

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"

_LANGUAGE_NAMES = {
    "en": "English (EN)",
    "te": "Telugu (TE)",
    "hi": "Hindi (HI)",
    "ta": "Tamil (TA)",
    "kn": "Kannada (KN)",
}

_STEPS = (
    "Welcome",
    "Consent",
    "Voice Intake & Confirmation",
    "Camera Assessment",
    "Vitals & Diagnostics",
    "Summary",
    "RMP Review",
)

# Fixed labels for the demonstration sentence. Not calculated from edits.
_GROUPS: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = (
    (
        "Primary symptoms",
        (
            ("Dry cough", "confirmed"),
            ("Mild fever", "confirmed"),
            ("Body aches", "confirmed"),
            ("Sore throat", "unknown"),
        ),
    ),
    (
        "Onset and duration",
        (
            ("Onset: yesterday morning", "confirmed"),
            ("Duration in hours", "unknown"),
        ),
    ),
    (
        "Severity",
        (("Difficulty breathing", "denied"),),
    ),
    (
        "Current medications",
        (
            ("Paracetamol 650mg, one dose", "confirmed"),
            ("Other daily medicines", "unknown"),
        ),
    ),
    (
        "Allergies and risk factors",
        (
            ("Known drug allergies", "denied"),
            ("Known food allergies", "unknown"),
            ("Pre-existing conditions", "unknown"),
        ),
    ),
)


def render_intake(copy: dict[str, str | list[str]]) -> None:
    """Draw the voice intake page. Recording here is a visual demonstration."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _consume_added_note()
    _render_top(copy)
    voice_col, summary_col = st.columns(2, vertical_alignment="top")
    with voice_col:
        with st.container(key="intake_voice"):
            _render_voice(copy)
    with summary_col:
        with st.container(key="intake_summary"):
            _render_summary(copy)
    _render_nav(copy)


def render_intake_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 03 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(INTAKE_KEY_CAPABILITIES)}</p>")


def render_screen_four_placeholder(copy: dict[str, str | list[str]]) -> None:
    """Temporary stop. Screen 04 is not built."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    st.html(
        "<div class='vx-placeholder'>"
        f"<h2>{_esc(copy['screen4_title'])}</h2>"
        f"<p>{_esc(copy['screen4_body'])}</p>"
        "</div>"
    )
    if st.button(str(copy["screen4_back"]), key="screen4_back", type="primary"):
        show_intake()
        st.rerun()


def _consume_added_note() -> None:
    """Append a note the patient already typed. Do this before the input widget."""
    pending = st.session_state.pop("intake_note_to_add", None)
    if not isinstance(pending, str) or not pending.strip():
        return
    addition = pending.strip()
    previous = str(st.session_state.patient_note).strip()
    st.session_state.patient_note = f"{previous}\n{addition}".strip() if previous else addition
    st.session_state.intake_added_draft = ""


def _render_top(copy: dict[str, str | list[str]]) -> None:
    language = _LANGUAGE_NAMES.get(str(st.session_state.language), "English (EN)")
    brand, meta = st.columns([1.15, 1], vertical_alignment="center")
    with brand:
        mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
        with mark:
            st.image(str(LOGO_PATH), width=52, alt="VINEXA")
        with name:
            st.html(
                "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                "<div class='vx-tag'>AI HEALTHCARE INTELLIGENCE</div>"
                "<div class='vx-tag'>ANY TIME CLINIC • HEALTH ATM</div>"
            )
    with meta:
        st.html(
            "<div class='vx-intake-meta'>"
            f"<span>{_esc(copy['kiosk'])}</span>"
            f"<span>{_esc(language)}</span>"
            f"<span>{_esc(copy['site'])}</span>"
            "</div>"
        )
    steps = []
    for number, label in enumerate(_STEPS, start=1):
        if number < 3:
            state = "is-done"
        elif number == 3:
            state = "is-current"
        else:
            state = "is-later"
        arrow = "<i>→</i>" if number < len(_STEPS) else ""
        steps.append(
            f"<li class='vx-intake-step {state}'>"
            f"<span>Step {number}:</span> {_esc(label)}</li>{arrow}"
        )
    st.html(f"<ol class='vx-intake-steps'>{''.join(steps)}</ol>")


def _render_voice(copy: dict[str, str | list[str]]) -> None:
    active = str(st.session_state.recording) == "active"
    badge = str(copy["intake_active_badge"] if active else copy["intake_standby_badge"])
    status = str(copy["intake_active_status"] if active else copy["intake_standby_status"])
    wave = "is-active" if active else "is-standby"
    st.html(
        f"<h2 class='vx-intake-title'>{_esc(copy['intake_title'])}</h2>"
        f"<p class='vx-intake-intro'>{_esc(copy['intake_intro'])}</p>"
        f"<div class='vx-mic-card {wave}'>"
        f"<div class='vx-mic-badge'>{_esc(badge)}</div>"
        f"<div class='vx-mic-row'>{_wave()}<div class='vx-mic-circle'>{_MIC}</div>{_wave()}</div>"
        f"<p class='vx-mic-status'>{_esc(status)}</p>"
        f"<p class='vx-demo-note'>{_esc(copy['intake_demo_note'])}</p>"
        "</div>"
    )
    if active:
        if st.button(str(copy["intake_stop"]), key="stop_recording", width="stretch"):
            _stop_recording()
            st.rerun()
    elif st.button(str(copy["intake_start"]), key="start_recording", width="stretch"):
        st.session_state.recording = "active"
        st.session_state.mic_enabled = False
        st.rerun()

    _ensure_transcript_box()
    original = str(st.session_state.transcript_original)
    quote = original if original else str(copy["intake_quote_empty"])
    st.html(f"<p class='vx-quote'>“{_esc(quote)}”</p>")
    st.html(f"<div class='vx-transcript-label'>{_esc(copy['intake_transcript_label'])}</div>")
    if original:
        st.html(f"<p class='vx-demo-caption'>{_esc(copy['intake_demo_caption'])}</p>")
    st.text_area(
        str(copy["intake_transcript_label"]),
        key="symptom_transcript",
        height=140,
        label_visibility="collapsed",
    )
    current = str(st.session_state.symptom_transcript)
    st.session_state.transcript_draft = current
    if bool(st.session_state.transcript_confirmed) and current != str(st.session_state.confirmed_transcript):
        st.session_state.transcript_confirmed = False
        st.rerun()
    if original and current != original:
        st.html(
            f"<p class='vx-edited-note'>{_esc(copy['intake_edited_note'])}</p>"
            f"<p class='vx-original'><strong>Original demonstration transcript.</strong> {_esc(original)}</p>"
        )
    if bool(st.session_state.transcript_confirmed):
        st.success(str(copy["intake_confirmed_status"]))
    else:
        st.info(str(copy["intake_unconfirmed_status"]))
    if bool(st.session_state.intake_edit_hint):
        st.html(f"<p class='vx-edit-hint'>{_esc(copy['intake_edit_hint'])}</p>")

    edit_col, confirm_col = st.columns(2)
    with edit_col:
        if st.button(str(copy["intake_edit"]), key="edit_transcript", width="stretch"):
            st.session_state.intake_edit_hint = True
            st.rerun()
    with confirm_col:
        if st.button(
            str(copy["intake_confirm"]),
            key="confirm_transcript",
            width="stretch",
            type="primary",
            disabled=not current.strip(),
        ) and current.strip():
            st.session_state.confirmed_transcript = current
            st.session_state.transcript_confirmed = True
            st.rerun()


def _ensure_transcript_box() -> None:
    """Restore the transcript if leaving the page dropped the text box."""
    if "symptom_transcript" not in st.session_state:
        st.session_state.symptom_transcript = str(st.session_state.transcript_draft)


def _stop_recording() -> None:
    """Leave the listening state. Fill the box only when it is still empty."""
    st.session_state.recording = "standby"
    st.session_state.mic_enabled = False
    current = str(st.session_state.get("symptom_transcript", ""))
    if not current.strip():
        st.session_state.symptom_transcript = DEMO_TRANSCRIPT
        st.session_state.transcript_original = DEMO_TRANSCRIPT


def _render_summary(copy: dict[str, str | list[str]]) -> None:
    original = str(st.session_state.transcript_original)
    current = str(st.session_state.symptom_transcript)
    st.html(
        f"<h2 class='vx-intake-title'>{_esc(copy['intake_summary_title'])}</h2>"
        f"<p class='vx-intake-intro'>{_esc(copy['intake_summary_intro'])}</p>"
    )
    if not original:
        st.html(f"<p class='vx-summary-wait'>{_esc(copy['intake_summary_wait'])}</p>")
    else:
        if current != original:
            st.html(f"<p class='vx-summary-edited'>{_esc(copy['intake_summary_edited'])}</p>")
        st.html(_pills_html(copy))
    st.html(f"<p class='vx-add-note'>{_esc(copy['intake_add_label'])}</p>")
    if "intake_added_draft" not in st.session_state:
        st.session_state.intake_added_draft = ""
    st.text_input(
        str(copy["intake_add_label"]),
        key="intake_added_draft",
        label_visibility="collapsed",
        placeholder="Type a missing detail",
    )
    if st.button(str(copy["intake_add_button"]), key="add_missing", width="stretch"):
        draft = str(st.session_state.get("intake_added_draft", "")).strip()
        if draft:
            st.session_state.intake_note_to_add = draft
            st.rerun()
    note = str(st.session_state.patient_note).strip()
    if note:
        st.html(
            "<div class='vx-patient-note'>"
            f"<strong>{_esc(copy['intake_added_title'])}</strong>"
            f"<p>{_esc(note)}</p>"
            "</div>"
        )


def _render_nav(copy: dict[str, str | list[str]]) -> None:
    back_col, cancel_col, alert_col, next_col = st.columns(
        [1, 1, 1.7, 1.35],
        vertical_alignment="center",
    )
    with back_col:
        if st.button(str(copy["intake_back"]), key="intake_back", width="stretch"):
            show_consent()
            st.rerun()
    with cancel_col:
        if st.button(str(copy["intake_cancel"]), key="intake_cancel", width="stretch"):
            st.session_state.intake_clear_requested = True
            show_welcome()
            st.rerun()
    with alert_col:
        st.html(f"<p class='vx-intake-alert'>{_esc(copy['intake_emergency'])}</p>")
        if st.button(
            f":material/emergency: {copy['emergency_button']}",
            key="intake_emergency",
            width="stretch",
        ):
            open_emergency(copy)
    with next_col:
        confirmed = bool(st.session_state.transcript_confirmed)
        if st.button(
            f"{copy['intake_proceed']}  →",
            key="intake_proceed",
            width="stretch",
            type="primary",
            disabled=not confirmed,
        ) and confirmed:
            show_camera()
            st.rerun()


def _pills_html(copy: dict[str, str | list[str]]) -> str:
    labels = {
        "confirmed": str(copy["state_confirmed"]),
        "unknown": str(copy["state_unknown"]),
        "denied": str(copy["state_denied"]),
    }
    sections: list[str] = []
    for title, pills in _GROUPS:
        chips = "".join(
            f"<span class='vx-pill is-{state}'>{_esc(name)} "
            f"<em>[{_esc(labels[state])}]</em></span>"
            for name, state in pills
        )
        sections.append(f"<h3 class='vx-group'>{_esc(title)}</h3><div class='vx-pills'>{chips}</div>")
    return "".join(sections)


def _wave() -> str:
    bars = "".join(f"<span style='animation-delay:{index * 0.08:.2f}s'></span>" for index in range(7))
    return f"<div class='vx-wave'>{bars}</div>"


def _esc(value: object) -> str:
    return html.escape(str(value))


_MIC = """
<svg viewBox="0 0 24 24" aria-hidden="true">
  <rect x="9" y="3" width="6" height="11" rx="3" fill="none" stroke="#ffffff" stroke-width="1.8"/>
  <path d="M6 11a6 6 0 0 0 12 0" fill="none" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M12 17v3" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>
</svg>
"""
