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
    "consent_ack_saved": False,
    "photo_authorized_saved": False,
    "camera_enabled": False,
    "recording": "standby",
    "transcript_original": "",
    "transcript_draft": "",
    "transcript_confirmed": False,
    "confirmed_transcript": "",
    "patient_note": "",
    "intake_edit_hint": False,
    "intake_clear_requested": False,
    "mic_enabled": False,
    "rash_photo_bytes": b"",
    "rash_photo_confirmed": False,
    "rash_camera_nonce": 0,
    "rash_clear_requested": False,
    "rash_retake_requested": False,
    "camera_started_at": 0.0,
    "session_cancel_requested": False,
}


def init_state() -> None:
    """Create each saved value once, the first time the page opens."""
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value
    if st.session_state.get("session_cancel_requested"):
        clear_camera_fields()
        clear_intake_fields()
        clear_consent_fields()
        st.session_state.session_cancel_requested = False
    if st.session_state.get("intake_clear_requested"):
        clear_intake_fields()
    if st.session_state.get("rash_clear_requested"):
        clear_camera_fields()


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
    """Old temporary stop. Agree and Continue now opens Screen 03."""
    st.session_state.view = "screen_03_placeholder"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_intake() -> None:
    """Open Screen 03. The microphone and camera stay off."""
    st.session_state.view = "intake"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_screen_four_placeholder() -> None:
    """Old temporary stop. Proceed now opens Screen 04."""
    st.session_state.view = "screen_04_placeholder"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_camera() -> None:
    """Open Screen 04. The camera turns on only with photography consent."""
    import time

    allowed = _photo_allowed()
    st.session_state.view = "camera"
    st.session_state.camera_enabled = allowed
    st.session_state.mic_enabled = False
    if float(st.session_state.get("camera_started_at") or 0) <= 0:
        st.session_state.camera_started_at = time.time()


def show_screen_five_placeholder() -> None:
    """Old temporary stop. Confirm Photo now opens Screen 05."""
    show_triage()


def show_triage() -> None:
    """Open Screen 05. The camera and microphone stay off."""
    st.session_state.view = "triage"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_screen_six_placeholder() -> None:
    """Temporary stop after Start Guided Tests. Screen 06 is not built."""
    st.session_state.view = "screen_06_placeholder"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def request_session_cancel() -> None:
    """Clear this demonstration visit on the next run and open Screen 01."""
    st.session_state.session_cancel_requested = True
    st.session_state.view = "welcome"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def _photo_allowed() -> bool:
    if "photo_authorized" in st.session_state:
        return bool(st.session_state.photo_authorized)
    return bool(st.session_state.get("photo_authorized_saved", False))


def clear_camera_fields() -> None:
    """Drop the in-memory photo. Consent choices are kept."""
    st.session_state.rash_photo_bytes = b""
    st.session_state.rash_photo_confirmed = False
    st.session_state.rash_camera_nonce = int(st.session_state.get("rash_camera_nonce", 0)) + 1
    st.session_state.camera_enabled = False
    st.session_state.rash_clear_requested = False
    st.session_state.rash_retake_requested = False
    st.session_state.camera_started_at = 0.0


def clear_consent_fields() -> None:
    """Drop the saved consent boxes so the next visit starts unchecked."""
    st.session_state.consent_ack_saved = False
    st.session_state.photo_authorized_saved = False
    st.session_state.consent_ack = False
    st.session_state.photo_authorized = False


def clear_intake_fields() -> None:
    """Forget the demonstration recording and transcript. Consent is kept."""
    st.session_state.recording = "standby"
    st.session_state.transcript_original = ""
    st.session_state.transcript_draft = ""
    st.session_state.transcript_confirmed = False
    st.session_state.confirmed_transcript = ""
    st.session_state.patient_note = ""
    st.session_state.symptom_transcript = ""
    st.session_state.intake_added_draft = ""
    st.session_state.intake_edit_hint = False
    st.session_state.mic_enabled = False
    st.session_state.intake_clear_requested = False
