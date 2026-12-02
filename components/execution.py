"""Screen 06: guided test execution with labelled demonstration readings.

No instrument is connected. A slot stays Pending until its sample is filled,
and a Pending slot is never marked validated.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import EXECUTION_KEY_CAPABILITIES
from components.header import open_operator_help
from components.state import (
    apply_next_demo_sample,
    execution_ready,
    repeat_execution,
    request_session_cancel,
    show_execution,
    show_screen_seven_placeholder,
)

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"

_LANGUAGE_NAMES = {
    "en": "English (EN)",
    "te": "Telugu (TE)",
    "hi": "Hindi (HI)",
    "ta": "Tamil (TA)",
    "kn": "Kannada (KN)",
}

_PROGRESS = (
    "Intake",
    "Triage",
    "Camera",
    "Vitals Setup",
    "Test Execution",
    "Validation",
    "Doctor Review",
)

_SLOT_KEYS = ("bp", "spo2", "temp")


def render_execution(copy: dict[str, str | list[str]]) -> None:
    """Draw the test execution page. Samples are not device readings."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    slots = _slots()
    _render_header(copy)
    left, right = st.columns([1, 1.05], vertical_alignment="top")
    with left:
        _render_steps(copy, slots)
    with right:
        _render_cards(copy, slots)
    _render_bottom(copy, execution_ready())


def render_execution_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 06 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(EXECUTION_KEY_CAPABILITIES)}</p>")


def render_screen_seven_placeholder(copy: dict[str, str | list[str]]) -> None:
    """Temporary stop. Screen 07 is not built. No device is read."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    st.html(
        "<div class='vx-placeholder'>"
        f"<h2>{_esc(copy['screen7_title'])}</h2>"
        f"<p>{_esc(copy['screen7_body'])}</p>"
        "</div>"
    )
    if st.button(str(copy["screen7_back"]), key="screen7_back", type="primary"):
        show_execution()
        st.rerun()


def _slots() -> dict[str, dict[str, str]]:
    stored = st.session_state.get("execution_slots")
    if isinstance(stored, dict):
        return stored
    return {}


def _render_header(copy: dict[str, str | list[str]]) -> None:
    language = _LANGUAGE_NAMES.get(str(st.session_state.language), "English (EN)")
    with st.container(key="execution_header"):
        brand, meta = st.columns([1.15, 1], vertical_alignment="center")
        with brand:
            mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
            with mark:
                st.image(str(LOGO_PATH), width=46, alt="VINEXA")
            with name:
                st.html(
                    "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                    f"<div class='vx-tag'>{_esc(copy['exec_kicker'])}</div>"
                    f"<div class='vx-tag'>{_esc(copy['exec_clinic'])}</div>"
                )
        with meta:
            st.html(
                "<div class='vx-exec-meta'>"
                f"<div class='vx-exec-step-label'>{_esc(copy['exec_step_label'])}</div>"
                f"<span>{_esc(copy['exec_session'])}</span>"
                f"<span>{_esc(copy['exec_site'])}</span>"
                f"<span class='vx-exec-lang'>{_esc(language)}</span>"
                "</div>"
            )
            if st.button(str(copy["exec_help"]), key="execution_help"):
                open_operator_help(copy)
        _render_progress()


def _render_progress() -> None:
    parts: list[str] = []
    for number, label in enumerate(_PROGRESS, start=1):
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
            f"<li class='vx-exec-step {state}'>"
            f"<span>{marker}</span>{_esc(label)}</li>"
        )
    st.html(f"<ol class='vx-exec-steps'>{''.join(parts)}</ol>")


def _render_steps(copy: dict[str, str | list[str]], slots: dict[str, dict[str, str]]) -> None:
    active = _active_index(slots)
    titles = (
        (str(copy["exec_step_1_title"]), str(copy["exec_step_1_body"]), "bp"),
        (str(copy["exec_step_2_title"]), str(copy["exec_step_2_body"]), "spo2"),
        (str(copy["exec_step_3_title"]), str(copy["exec_step_3_body"]), "temp"),
        (str(copy["exec_step_4_title"]), str(copy["exec_step_4_body"]), ""),
    )
    st.html(
        f"<p class='vx-exec-kicker'>{_esc(copy['exec_left_kicker'])}</p>"
        f"<h2 class='vx-exec-title'>{_esc(copy['exec_left_title'])}</h2>"
        f"<p class='vx-exec-intro'>{_esc(copy['exec_left_intro'])}</p>"
    )
    for index, (title, body, key) in enumerate(titles):
        filled = key == "" or _is_demo(slots.get(key))
        if index == 3:
            state = "is-active" if active == 3 else ""
            badge = ""
        elif filled:
            state = "is-done"
            badge = f"<b>{_esc(copy['exec_reading_complete'])}</b>"
        else:
            state = "is-active" if index == active else "is-wait"
            badge = f"<b class='is-wait'>{_esc(copy['exec_reading_pending'])}</b>"
        mark = "✓" if filled and index < 3 else str(index + 1)
        st.html(
            f"<article class='vx-exec-guide {state}'>"
            f"<span class='vx-exec-num'>{mark}</span>"
            "<div>"
            f"<h3>{_esc(title)} {badge}</h3>"
            f"<p>{_esc(body)}</p>"
            "</div></article>"
        )
        if index == active and index < 3:
            if st.button(str(copy["exec_sample_button"]), key="execution_sample"):
                apply_next_demo_sample()
                st.rerun()
    poses = (
        (_ICON_BP, str(copy["exec_pose_1"])),
        (_ICON_OX, str(copy["exec_pose_2"])),
        (_ICON_TEMP, str(copy["exec_pose_3"])),
    )
    icons = "".join(
        f"<figure>{icon}<figcaption>{_esc(label)}</figcaption></figure>"
        for icon, label in poses
    )
    st.html(f"<div class='vx-exec-poses'>{icons}</div>")


def _render_cards(copy: dict[str, str | list[str]], slots: dict[str, dict[str, str]]) -> None:
    cards = (
        ("bp", "exec_card_1_title", ("exec_card_1_stable", "exec_card_1_range", "exec_card_1_cal")),
        ("spo2", "exec_card_2_title", ("exec_card_2_signal", "exec_card_2_range", "exec_card_2_wave")),
        ("temp", "exec_card_3_title", ("exec_card_3_accuracy", "exec_card_3_range", "exec_card_3_ambient")),
    )
    blocks: list[str] = []
    for key, title_key, notes in cards:
        slot = slots.get(key) or {}
        if _is_demo(slot):
            notes_html = "".join(f"<li>{_esc(copy[note])}</li>" for note in notes)
            blocks.append(
                "<article class='vx-exec-read'>"
                f"<h3>{_esc(copy[title_key])}</h3>"
                f"<p class='vx-exec-device'>Device ID: {_esc(slot.get('device_id', ''))}</p>"
                "<p class='vx-exec-value'>"
                f"<strong>{_esc(slot.get('value', ''))}</strong> "
                f"<span>{_esc(slot.get('unit', ''))}</span></p>"
                f"<p>{_esc(slot.get('detail', ''))}</p>"
                f"<span class='vx-exec-demo'>{_esc(copy['exec_demo_chip'])}</span>"
                f"<span class='vx-exec-ok'>{_esc(copy['exec_validated'])}</span>"
                f"<p class='vx-exec-honest'>{_esc(copy['exec_not_patient'])}</p>"
                f"<ul>{notes_html}"
                f"<li>{_esc(copy['exec_direct'])}</li>"
                f"<li>{_esc(copy['exec_time'])}</li></ul>"
                "</article>"
            )
        else:
            blocks.append(
                "<article class='vx-exec-read is-pending'>"
                f"<h3>{_esc(copy[title_key])}</h3>"
                f"<p class='vx-exec-value'><strong>{_esc(copy['exec_reading_pending'])}</strong></p>"
                f"<p>{_esc(copy['exec_pending_body'])}</p>"
                "</article>"
            )
    st.html(
        f"<p class='vx-exec-kicker'>{_esc(copy['exec_right_kicker'])}</p>"
        f"<h2 class='vx-exec-title'>{_esc(copy['exec_right_title'])}</h2>"
        f"<p class='vx-exec-intro'>{_esc(copy['exec_right_intro'])}</p>"
        f"{''.join(blocks)}"
    )
    if execution_ready():
        st.html(
            "<section class='vx-exec-banner'>"
            f"<span>✓</span><div><h3>{_esc(copy['exec_banner_title'])}</h3>"
            f"<p>{_esc(copy['exec_banner_body'])}</p>"
            f"<b>{_esc(copy['exec_banner_demo'])}</b></div></section>"
        )
    else:
        st.html(
            "<section class='vx-exec-banner is-wait'>"
            f"<p>{_esc(copy['exec_banner_wait'])}</p></section>"
        )


def _render_bottom(copy: dict[str, str | list[str]], ready: bool) -> None:
    actions, note, start = st.columns([1.05, 1.15, 1.05], vertical_alignment="center")
    with actions:
        cancel_col, repeat_col = st.columns(2)
        with cancel_col:
            if st.button(str(copy["exec_cancel"]), key="execution_cancel", width="stretch"):
                request_session_cancel()
                st.rerun()
        with repeat_col:
            if st.button(str(copy["exec_repeat"]), key="execution_repeat", width="stretch"):
                repeat_execution()
                st.rerun()
    with note:
        st.html(f"<p class='vx-exec-notice'>{_esc(copy['exec_notice'])}</p>")
    with start:
        if st.button(
            str(copy["exec_proceed"]),
            key="execution_proceed",
            width="stretch",
            type="primary",
            disabled=not ready,
        ) and ready:
            show_screen_seven_placeholder()
            st.rerun()


def _active_index(slots: dict[str, dict[str, str]]) -> int:
    for index, key in enumerate(_SLOT_KEYS):
        if not _is_demo(slots.get(key)):
            return index
    return 3


def _is_demo(slot: dict[str, str] | None) -> bool:
    if not slot:
        return False
    return slot.get("status") == "demo" and bool(str(slot.get("value") or "").strip())


def _esc(value: object) -> str:
    return html.escape(str(value))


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
