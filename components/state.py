"""Remember this visit's choices.

Streamlit runs the script again after every click. session_state is the
notebook that keeps language, text size, audio, and the open view.
"""

from __future__ import annotations

import streamlit as st

# Five text sizes. Step 2 is the normal size in the middle.
FONT_STEP_MIN = 0
FONT_STEP_MAX = 4
DEFAULT_FONT_STEP = 2

DEFAULTS = {
    "language": "en",
    "font_step": DEFAULT_FONT_STEP,
    "audio_on": True,
    "view": "welcome",
    "consent_ack": False,
    "photo_authorized": False,
    "camera_enabled": False,
}


def init_state() -> None:
    """Create each saved value once, the first time the page opens."""
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value


def set_language(code: str) -> None:
    st.session_state.language = code


def change_font(delta: int) -> None:
    step = int(st.session_state.font_step) + delta
    st.session_state.font_step = max(FONT_STEP_MIN, min(FONT_STEP_MAX, step))


def toggle_audio() -> None:
    st.session_state.audio_on = not bool(st.session_state.audio_on)


def show_placeholder() -> None:
    st.session_state.view = "screen_02_placeholder"


def show_welcome() -> None:
    st.session_state.view = "welcome"


def show_consent() -> None:
    """Open Screen 02. The camera stays off."""
    st.session_state.view = "consent"
    st.session_state.camera_enabled = False


def show_screen_three_placeholder() -> None:
    """Temporary stop. Screen 03 is not built."""
    st.session_state.view = "screen_03_placeholder"
    st.session_state.camera_enabled = False
