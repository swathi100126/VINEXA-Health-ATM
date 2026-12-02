"""Screen 04: rash camera capture and preview.

The browser camera is created only on this screen, and only when Screen 02
photography consent is already true. The picture stays in session memory.
Nothing is written to disk, a database, or an external service.
"""

from __future__ import annotations

import html
import io
import time
from pathlib import Path

import streamlit as st

from components.copy import CAMERA_KEY_CAPABILITIES
from components.footer import open_emergency
from components.header import open_operator_help
from components.state import (
    show_camera,
    show_intake,
    show_triage,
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
    "Intake",
    "Triage",
    "History Review",
    "Rash Camera Capture",
    "Device Vitals",
    "Summary & RMP Review",
)


def render_camera(copy: dict[str, str | list[str]]) -> None:
    """Draw the rash camera page. The widget exists only with consent."""
    st.session_state.mic_enabled = False
    _apply_retake()
    allowed = _photo_allowed()
    has_photo = bool(st.session_state.rash_photo_bytes)
    st.session_state.camera_enabled = allowed and not has_photo
    _render_top(copy, allowed, has_photo)
    _render_steps()
    left, right = st.columns([1.25, 1], vertical_alignment="top")
    with left:
        _render_capture(copy, allowed, has_photo)
    with right:
        _render_cards(copy)
    _render_bottom(copy)


def render_camera_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 04 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(CAMERA_KEY_CAPABILITIES)}</p>")


def render_screen_five_placeholder(copy: dict[str, str | list[str]]) -> None:
    """Temporary stop. Screen 05 is not built. The camera is not shown."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    st.html(
        "<div class='vx-placeholder'>"
        f"<h2>{_esc(copy['screen5_title'])}</h2>"
        f"<p>{_esc(copy['screen5_body'])}</p>"
        "</div>"
    )
    if st.button(str(copy["screen5_back"]), key="screen5_back", type="primary"):
        show_camera()
        st.rerun()


def _apply_retake() -> None:
    """Clear the saved picture before the camera widget is created."""
    if not st.session_state.pop("rash_retake_requested", False):
        return
    st.session_state.rash_photo_bytes = b""
    st.session_state.rash_photo_confirmed = False
    st.session_state.rash_camera_nonce = int(st.session_state.rash_camera_nonce) + 1


def _photo_allowed() -> bool:
    if "photo_authorized" in st.session_state:
        return bool(st.session_state.photo_authorized)
    return bool(st.session_state.get("photo_authorized_saved", False))


def _render_top(copy: dict[str, str | list[str]], allowed: bool, has_photo: bool) -> None:
    language = _LANGUAGE_NAMES.get(str(st.session_state.language), "English (EN)")
    if allowed and not has_photo:
        pill = str(copy["camera_pill_on"])
        pill_class = "is-on"
    elif has_photo:
        pill = str(copy["camera_pill_preview"])
        pill_class = "is-saved"
    else:
        pill = str(copy["camera_pill_off"])
        pill_class = "is-off"
    brand, meta = st.columns([1.05, 1.2], vertical_alignment="center")
    with brand:
        mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
        with mark:
            st.image(str(LOGO_PATH), width=48, alt="VINEXA")
        with name:
            st.html(
                "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                f"<div class='vx-tag'>{_esc(copy['camera_kicker'])}</div>"
                f"<div class='vx-tag'>{_esc(copy['camera_clinic'])}</div>"
            )
    with meta:
        st.html(
            "<div class='vx-camera-meta'>"
            f"<span>{_esc(copy['kiosk'])}</span>"
            f"<span>{_esc(copy['site'])}</span>"
            f"<span>{_esc(language)}</span>"
            f"<span class='vx-cam-pill {pill_class}'>{_esc(pill)}</span>"
            "</div>"
        )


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
            f"<li class='vx-cam-step {state}'>"
            f"<span>{marker}</span>{_esc(label)}</li>"
        )
    st.html(f"<ol class='vx-cam-steps'>{''.join(parts)}</ol>")


def _render_capture(copy: dict[str, str | list[str]], allowed: bool, has_photo: bool) -> None:
    st.html(
        f"<h2 class='vx-intake-title'>{_esc(copy['camera_step_title'])}</h2>"
        f"<p class='vx-intake-intro'>{_esc(copy['camera_step_intro'])}</p>"
    )
    with st.container(key="rash_preview"):
        if has_photo:
            st.html(
                "<div class='vx-cam-badge'>"
                f"{_esc(copy['camera_preview_caption'])}</div>"
            )
            st.image(io.BytesIO(bytes(st.session_state.rash_photo_bytes)), width="stretch")
        elif allowed:
            st.html(
                "<div class='vx-cam-badge is-live'>"
                f"{_esc(copy['camera_live'])}</div>"
                f"<p class='vx-cam-position'>{_esc(copy['camera_position'])}</p>"
            )
            nonce = int(st.session_state.rash_camera_nonce)
            shot = st.camera_input(
                str(copy["camera_live"]),
                key=f"rash_cam_{nonce}",
                label_visibility="collapsed",
            )
            if shot is not None:
                data = shot.getvalue()
                if data and data != bytes(st.session_state.rash_photo_bytes):
                    st.session_state.rash_photo_bytes = data
                    st.session_state.rash_photo_confirmed = False
                    st.session_state.camera_enabled = False
                    st.rerun()
            if st.button(str(copy["camera_retry"]), key="camera_retry", width="content"):
                st.session_state.rash_retake_requested = True
                st.rerun()
        else:
            st.session_state.camera_enabled = False
            st.html(
                "<div class='vx-cam-denied'>"
                f"<p>{_esc(copy['camera_need_permission'])}</p>"
                "</div>"
            )
        st.html(f"<div class='vx-brackets' aria-hidden='true'>{_CORNERS}</div>")
    st.html(f"<p class='vx-cam-quality'>{_esc(copy['camera_quality'])}</p>")
    retake_col, confirm_col = st.columns(2)
    with retake_col:
        if st.button(str(copy["camera_retake"]), key="camera_retake", width="stretch"):
            st.session_state.rash_retake_requested = True
            st.rerun()
    with confirm_col:
        ready = has_photo
        if st.button(
            str(copy["camera_confirm"]),
            key="camera_confirm",
            width="stretch",
            type="primary",
            disabled=not ready,
        ) and ready:
            st.session_state.rash_photo_confirmed = True
            show_triage()
            st.rerun()


def _render_cards(copy: dict[str, str | list[str]]) -> None:
    steps = (
        ("1", str(copy["camera_guide_1"])),
        ("2", str(copy["camera_guide_2"])),
        ("3", str(copy["camera_guide_3"])),
    )
    items = "".join(
        f"<li><span>{number}</span>{_esc(text)}</li>" for number, text in steps
    )
    st.html(
        "<section class='vx-cam-card'>"
        f"<h3>{_esc(copy['camera_guide_title'])}</h3>"
        f"<ol class='vx-cam-guide'>{items}</ol>"
        "</section>"
        "<section class='vx-cam-card is-privacy'>"
        f"<h3>{_LOCK}{_esc(copy['camera_privacy_title'])}</h3>"
        f"<p>{_esc(copy['camera_privacy_body'])}</p>"
        "</section>"
        "<section class='vx-cam-card'>"
        f"<h3>{_esc(copy['camera_next_title'])}</h3>"
        f"<p>{_esc(copy['camera_next_body'])}</p>"
        "</section>"
    )


def _render_bottom(copy: dict[str, str | list[str]]) -> None:
    if float(st.session_state.get("camera_started_at") or 0) <= 0:
        st.session_state.camera_started_at = time.time()
    elapsed = max(0, int(time.time() - float(st.session_state.camera_started_at)))
    minutes, seconds = divmod(elapsed, 60)
    timer = f"{minutes:02d}:{seconds:02d}"
    alert_col, tools_col = st.columns([1.4, 1.6], vertical_alignment="center")
    with alert_col:
        st.html(f"<p class='vx-intake-alert'>{_esc(copy['camera_emergency'])}</p>")
        if st.button(
            f":material/emergency: {copy['camera_emergency_button']}",
            key="camera_emergency",
            width="content",
        ):
            open_emergency(copy)
    with tools_col:
        st.html(
            "<p class='vx-cam-timer'>"
            f"{_esc(copy['camera_timer_label'])}: {timer}</p>"
        )
        help_col, cancel_col, back_col = st.columns(3)
        with help_col:
            if st.button(str(copy["camera_help"]), key="camera_help", width="stretch"):
                open_operator_help(copy)
        with cancel_col:
            if st.button(str(copy["camera_cancel"]), key="camera_cancel", width="stretch"):
                st.session_state.rash_clear_requested = True
                show_welcome()
                st.rerun()
        with back_col:
            if st.button(str(copy["camera_back"]), key="camera_back", width="stretch"):
                st.session_state.rash_clear_requested = True
                show_intake()
                st.rerun()


def _esc(value: object) -> str:
    return html.escape(str(value))


_CORNERS = (
    "<i class='tl'></i><i class='tr'></i><i class='bl'></i><i class='br'></i>"
)

_LOCK = """
<svg class="vx-lock" viewBox="0 0 24 24" aria-hidden="true">
  <rect x="5" y="10" width="14" height="10" rx="2" fill="none" stroke="#1B8FD0" stroke-width="1.8"/>
  <path d="M8 10V8a4 4 0 0 1 8 0v2" fill="none" stroke="#1B8FD0" stroke-width="1.8"/>
</svg>
"""
