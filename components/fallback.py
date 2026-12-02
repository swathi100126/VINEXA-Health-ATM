"""Screen 09: unusable photo and offline analyzer fallback.

The forearm picture is a labelled demonstration. No rash condition is
assigned, and manual numbers are stored only after an operator attests.
Nothing is sent to a device, Supabase, or Groq.
"""

from __future__ import annotations

import html
from datetime import datetime, timedelta, timezone
from pathlib import Path

import streamlit as st

from components.copy import FALLBACK_KEY_CAPABILITIES
from components.footer import open_emergency
from components.header import open_operator_help
from components.state import (
    defer_blood_tests,
    defer_photo_assessment,
    fallback_block_reason,
    fallback_ready,
    proceed_to_clinician,
    request_session_cancel,
    retake_from_fallback,
    save_manual_entry,
    set_language,
)

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"
DEMO_ARM = Path(__file__).resolve().parent.parent / "assets" / "demo_forearm.png"
_IST = timezone(timedelta(hours=5, minutes=30))

_LANGUAGE_LABELS = {
    "en": "English (EN)",
    "te": "Telugu (TE)",
    "hi": "Hindi (HI)",
    "ta": "Tamil (TA)",
    "kn": "Kannada (KN)",
}

_STEPS = (
    "Intake",
    "Triage",
    "History Review",
    "Camera & Device Fallback",
    "Vitals",
    "Synthesis",
    "Doctor Review",
)


def render_fallback(copy: dict[str, str | list[str]]) -> None:
    """Draw the fallback page. The camera and microphone stay off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_header(copy)
    _render_banner(copy)
    left, right = st.columns([1.05, 1], vertical_alignment="top")
    with left:
        st.html(f"<h2 class='vx-fb-section'>{_esc(copy['fb_photo_section'])}</h2>")
        with st.container(key="fallback_photo_card"):
            _render_photo(copy)
    with right:
        st.html(f"<h2 class='vx-fb-section'>{_esc(copy['fb_analyzer_section'])}</h2>")
        with st.container(key="fallback_analyzer_card"):
            _render_analyzer(copy)
    _render_bottom(copy)


def render_fallback_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 09 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(FALLBACK_KEY_CAPABILITIES)}</p>")


def _render_header(copy: dict[str, str | list[str]]) -> None:
    clock = datetime.now(_IST).strftime("%d %b %Y • %H:%M IST")
    with st.container(key="fallback_header"):
        brand, meta = st.columns([1.25, 0.9], vertical_alignment="center")
        with brand:
            mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
            with mark:
                st.image(str(LOGO_PATH), width=46, alt="VINEXA")
            with name:
                st.html(
                    "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                    f"<div class='vx-tag'>{_esc(copy['fb_kicker'])}</div>"
                    f"<div class='vx-fb-screen'>{_esc(copy['fb_title'])}</div>"
                )
        with meta:
            st.html(
                "<div class='vx-fb-meta'>"
                f"<span>{_esc(copy['fb_session'])}</span>"
                f"<span>{_esc(copy['fb_site'])}</span>"
                f"<span>{_esc(clock)}</span>"
                "</div>"
            )
            _language_selector()
        _render_steps()


def _language_selector() -> None:
    labels = list(_LANGUAGE_LABELS.values())
    codes = list(_LANGUAGE_LABELS)
    current = str(st.session_state.language)
    if current not in _LANGUAGE_LABELS:
        current = "en"
    choice = st.selectbox(
        "Language",
        labels,
        index=codes.index(current),
        key="fallback_language",
        label_visibility="collapsed",
    )
    selected = codes[labels.index(str(choice))]
    if selected != st.session_state.language:
        set_language(selected)
        st.rerun()


def _render_steps() -> None:
    parts: list[str] = []
    for number, label in enumerate(_STEPS, start=1):
        if number < 4:
            state = "is-done"
            marker = "✓"
        elif number == 4:
            state = "is-current"
            marker = "4"
        else:
            state = "is-later"
            marker = str(number)
        parts.append(
            f"<li class='vx-fb-step {state}'>"
            f"<span>{marker}</span>{_esc(label)}</li>"
        )
    st.html(f"<ol class='vx-fb-steps'>{''.join(parts)}</ol>")


def _render_banner(copy: dict[str, str | list[str]]) -> None:
    st.html(
        "<section class='vx-fb-banner'>"
        f"{_WARN}"
        "<div class='vx-fb-banner-copy'>"
        f"<h2>{_esc(copy['fb_banner_title'])}</h2>"
        f"<p><b>{_esc(copy['fb_banner_heading'])}</b> {_esc(copy['fb_banner_body'])}</p>"
        "</div>"
        f"<span class='vx-fb-mode'>{_esc(copy['fb_mode'])}</span>"
        "</section>"
    )


def _render_photo(copy: dict[str, str | list[str]]) -> None:
    st.html(
        f"<h3 class='vx-fb-card-title'>{_esc(copy['fb_photo_step'])}</h3>"
        f"<p class='vx-fb-intro'>{_esc(copy['fb_photo_intro'])}</p>"
    )
    shot, warning = st.columns([1.05, 1], vertical_alignment="center")
    with shot:
        if DEMO_ARM.is_file():
            st.image(
                str(DEMO_ARM),
                width="stretch",
                alt="Demonstration forearm, not this patient's photograph",
            )
        st.html(f"<p class='vx-fb-demo-label'>{_esc(copy['fb_demo_label'])}</p>")
    with warning:
        fails = (
            ("fb_fail_1_title", "fb_fail_1_body"),
            ("fb_fail_2_title", "fb_fail_2_body"),
            ("fb_fail_3_title", "fb_fail_3_body"),
        )
        items = "".join(
            "<li><span class='vx-fb-x'>×</span><div>"
            f"<b>{_esc(copy[title])}</b> {_esc(copy[body])}</div></li>"
            for title, body in fails
        )
        st.html(
            "<aside class='vx-fb-quality'>"
            f"<h3>{_esc(copy['fb_quality_title'])}<br>{_esc(copy['fb_quality_sub'])}</h3>"
            f"<ul>{items}</ul>"
            "</aside>"
        )
    st.html(f"<p class='vx-fb-note'>{_esc(copy['fb_photo_note'])}</p>")
    if st.button(
        f":material/photo_camera: {copy['fb_retake']}",
        key="fallback_retake",
        width="stretch",
    ):
        retake_from_fallback()
        st.rerun()
    if st.button(
        f":material/arrow_forward: {copy['fb_skip']}",
        key="fallback_skip",
        width="stretch",
    ):
        defer_photo_assessment()
        st.rerun()
    st.html(f"<p class='vx-fb-fine'>{_esc(copy['fb_skip_note'])}</p>")
    if st.session_state.get("photo_assessment") == "deferred":
        st.html(f"<p class='vx-fb-status'>{_esc(copy['fb_photo_deferred'])}</p>")


def _render_analyzer(copy: dict[str, str | list[str]]) -> None:
    st.html(
        f"<h3 class='vx-fb-card-title'>{_esc(copy['fb_analyzer_title'])}</h3>"
        f"<p class='vx-fb-intro'>{_esc(copy['fb_analyzer_intro'])}</p>"
        "<aside class='vx-fb-offline'>"
        f"{_UNPLUG}"
        "<div>"
        f"<h3>{_esc(copy['fb_conn_title'])}</h3>"
        f"<p>{_esc(copy['fb_conn_body'])}</p>"
        f"<p class='vx-fb-fine'>{_esc(copy['fb_conn_demo'])}</p>"
        "</div></aside>"
    )
    manual, defer = st.columns(2, vertical_alignment="top")
    with manual:
        _render_manual(copy)
    with defer:
        _render_defer(copy)
    st.html(f"<p class='vx-fb-rmp'>{_esc(copy['fb_rmp'])}</p>")


def _render_manual(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="fallback_manual_card"):
        st.html(
            f"{_PERSON}"
            f"<h3 class='vx-fb-option-title'>{_esc(copy['fb_manual_title'])}</h3>"
            f"<p class='vx-fb-sub'>{_esc(copy['fb_manual_sub'])}</p>"
            f"<p class='vx-fb-option-copy'>{_esc(copy['fb_manual_body'])}</p>"
        )
        sugar, hemo = st.columns(2)
        with sugar:
            st.text_input(str(copy["fb_rbs_label"]), key="fallback_rbs")
            st.caption(str(copy["fb_rbs_unit"]))
        with hemo:
            st.text_input(str(copy["fb_hb_label"]), key="fallback_hb")
            st.caption(str(copy["fb_hb_unit"]))
        st.html(f"<p class='vx-fb-fine'>{_esc(copy['fb_manual_note'])}</p>")
        if st.button(
            f":material/edit: {copy['fb_manual_button']}",
            key="fallback_manual",
            width="stretch",
        ):
            st.session_state.fallback_dialog_open = True
            st.rerun()
        if st.session_state.get("fallback_dialog_open"):
            _open_manual_dialog(copy)
        record = st.session_state.get("manual_entry")
        if st.session_state.get("blood_path") == "manual" and isinstance(record, dict):
            st.html(
                "<p class='vx-fb-saved'>"
                f"<b>{_esc(copy['fb_manual_label'])}</b><br>"
                f"RBS {_esc(record.get('rbs_value'))} {_esc(record.get('rbs_unit'))}"
                f" • Hb {_esc(record.get('hb_value'))} {_esc(record.get('hb_unit'))}<br>"
                f"Operator {_esc(record.get('operator_id'))} • {_esc(record.get('entered_at'))}<br>"
                f"Source: {_esc(record.get('source'))}. {_esc(copy['fb_not_device'])}</p>"
            )


def _open_manual_dialog(copy: dict[str, str | list[str]]) -> None:
    rbs = str(st.session_state.get("fallback_rbs") or "")
    hb = str(st.session_state.get("fallback_hb") or "")

    @st.dialog(
        str(copy["fb_dialog_title"]),
        width="medium",
        dismissible=False,
        icon=":material/badge:",
    )
    def _dialog() -> None:
        st.write(str(copy["fb_dialog_note"]))
        st.text_input(str(copy["fb_staff_label"]), key="fallback_staff_id")
        st.checkbox(str(copy["fb_attest"]), key="fallback_attest")
        st.write(f"Random Blood Sugar (RBS): {rbs or '—'} mg/dL")
        st.write(f"Hemoglobin (Hb): {hb or '—'} g/dL")
        save_col, close_col = st.columns(2)
        with save_col:
            if st.button(str(copy["fb_save"]), key="fallback_save_manual", type="primary"):
                error = save_manual_entry(
                    rbs,
                    hb,
                    str(st.session_state.get("fallback_staff_id") or ""),
                    bool(st.session_state.get("fallback_attest")),
                )
                if error:
                    st.error(error)
                else:
                    st.session_state.fallback_dialog_open = False
                    st.rerun()
        with close_col:
            if st.button("Close", key="fallback_close_manual"):
                st.session_state.fallback_dialog_open = False
                st.rerun()

    _dialog()


def _render_defer(copy: dict[str, str | list[str]]) -> None:
    chosen = st.session_state.get("blood_path") == "deferred"
    badge = (
        f"<span class='vx-fb-deferred'>{_esc(copy['fb_deferred'])}</span>"
        if chosen
        else ""
    )
    if chosen:
        st.html(
            "<style>.st-key-fallback_defer_card {"
            "border-color:#0E7A45 !important;"
            "box-shadow:inset 0 0 0 1px #0E7A45;}</style>"
        )
    with st.container(key="fallback_defer_card"):
        st.html(
            f"{_CHECK}"
            f"<h3 class='vx-fb-option-title'>{_esc(copy['fb_defer_title'])}</h3>"
            f"<p class='vx-fb-option-copy'>{_esc(copy['fb_defer_body'])}</p>"
            f"<span class='vx-fb-recommend'>{_esc(copy['fb_defer_badge'])}</span>"
            f"{badge}"
        )
        if st.button(
            f":material/check_circle: {copy['fb_defer_button']}",
            key="fallback_defer",
            width="stretch",
        ):
            defer_blood_tests()
            st.rerun()


def _render_bottom(copy: dict[str, str | list[str]]) -> None:
    ready = fallback_ready()
    left, mid, right = st.columns([1.15, 1.35, 1.15], vertical_alignment="center")
    with left:
        cancel_col, help_col = st.columns(2)
        with cancel_col:
            if st.button(str(copy["fb_cancel"]), key="fallback_cancel", width="stretch"):
                request_session_cancel()
                st.rerun()
        with help_col:
            if st.button(
                f":material/call: {copy['fb_help']}",
                key="fallback_help",
                width="stretch",
            ):
                open_operator_help(copy)
    with mid:
        st.html(
            "<p class='vx-fb-alert'>"
            f"<b>{_esc(copy['fb_emergency_label'])}</b> {_esc(copy['fb_emergency_body'])}</p>"
        )
        if st.button(
            f":material/emergency: {copy['fb_emergency_button']}",
            key="fallback_emergency",
            width="content",
        ):
            open_emergency(copy)
    with right:
        if st.button(
            str(copy["fb_proceed"]),
            key="fallback_proceed",
            width="stretch",
            disabled=not ready,
        ):
            if proceed_to_clinician():
                st.rerun()
        st.html(f"<p class='vx-fb-proceed-note'>{_esc(copy['fb_proceed_note'])}</p>")
        reason = fallback_block_reason()
        if reason:
            st.html(f"<p class='vx-fb-block'>{_esc(reason)}</p>")


def _esc(value: object) -> str:
    return html.escape(str(value))


_WARN = """
<svg class="vx-fb-warn" viewBox="0 0 24 24" aria-hidden="true">
  <path d="M12 3 2 20h20L12 3z" fill="#F6A21C"/>
  <path d="M12 9v5" stroke="#7A4B00" stroke-width="1.8" stroke-linecap="round"/>
  <circle cx="12" cy="16.6" r="0.9" fill="#7A4B00"/>
</svg>
"""

_UNPLUG = """
<svg class="vx-fb-plug" viewBox="0 0 24 24" aria-hidden="true">
  <path d="M8 8V4M16 8V4M7 8h10v4a5 5 0 0 1-10 0V8z" fill="none" stroke="#C2410C" stroke-width="1.7" stroke-linecap="round"/>
  <path d="M12 17v3M4 4l16 16" fill="none" stroke="#C2410C" stroke-width="1.7" stroke-linecap="round"/>
</svg>
"""

_PERSON = """
<svg class="vx-fb-mini" viewBox="0 0 24 24" aria-hidden="true">
  <circle cx="12" cy="8" r="3" fill="none" stroke="#145A94" stroke-width="1.7"/>
  <path d="M6 19c1.2-3 3.2-4.5 6-4.5S16.8 16 18 19" fill="none" stroke="#145A94" stroke-width="1.7" stroke-linecap="round"/>
</svg>
"""

_CHECK = """
<svg class="vx-fb-mini" viewBox="0 0 24 24" aria-hidden="true">
  <circle cx="12" cy="12" r="8" fill="none" stroke="#0E7A45" stroke-width="1.7"/>
  <path d="M8.5 12.2 11 14.6 15.5 9.6" fill="none" stroke="#0E7A45" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
"""
