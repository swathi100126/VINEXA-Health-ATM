"""Screen 14: source history, transcript provenance, and lab findings.

The transcript, symptom tags, and lab figures are fictional sample content.
Nothing here plays a recording, reads a device, or signs a review.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import RMP_SOURCE_KEY_CAPABILITIES
from components.state import show_rmp_queue

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"
DOCTOR_PATH = Path(__file__).resolve().parent.parent / "assets" / "doctor_avatar.png"
PHOTO_PATH = Path(__file__).resolve().parent.parent / "assets" / "demo_forearm.png"
_AUDIO_SECONDS = 98

_TURNS = (
    ("00:02 – 00:15", "I have had a mild fever and a burning dry cough since yesterday morning, body aches all over, feeling slightly tired."),
    ("00:16 – 00:28", "The rash on my right forearm started about two days ago after being outdoors. It's quite itchy, but no blisters or pus."),
    ("00:29 – 00:42", "No breathing difficulty, no chest pain. Took one Paracetamol 650mg tablet last night. No known drug allergies, never had anything like this."),
)

_CHIEF = (
    ("Dry Cough", "confirmed", "Audio 00:02"),
    ("Mild Fever", "confirmed", "Audio 00:08"),
    ("Pruritic Forearm Rash", "confirmed", "Audio 00:16"),
    ("Body Aches / Myalgia", "confirmed", "Audio 00:12"),
    ("Sore Throat", "denied", ""),
    ("Nausea / Vomiting", "denied", "Patient Touch Confirmation"),
)
_ONSET = (
    ("Rash Onset: ~48 Hours Ago", "confirmed", "Audio 00:16"),
    ("Fever Onset: ~36 Hours Ago", "confirmed", "Audio 00:03"),
    ("Progression: Stable / Localized", "confirmed", ""),
)
_FLAGS = (
    ("Dyspnea / Shortness of Breath", "denied", "Audio 00:29"),
    ("Chest Pain / Pressure", "denied", "Audio 00:23"),
    ("Dizziness / Syncope", "denied", ""),
)
_HISTORY = (
    ("Known Drug Allergies (NKDA)", "denied", ""),
    ("Topical / Contact Allergies", "unknown", "Not reported"),
    ("Pre-existing Hypertension", "unknown", ""),
    ("Diabetes Mellitus", "unknown", ""),
)

_LABS = (
    {
        "title": "HEMOGLOBIN (Hb) – Point-of-Care",
        "device": "ATC-POC-Hb-01 (Abbott Afinion) • Port: USB-3 • 21:31 IST",
        "raw": "RAW: Hb_Conc=13.84 g_dL | Status: OK",
        "value": "13.8 g/dL",
        "flag": "NORMAL",
        "range": "13.5 – 17.5 g/dL",
        "lines": (),
    },
    {
        "title": "HbA1c (Glycated Hb) – Point-of-Care",
        "device": "ATC-POC-A1C-02 (Siemens DCA) • Port: USB-4 • 21:31 IST",
        "raw": "RAW: A1c_NGSP=5.62 % | IFCC=38 mmol/mol",
        "value": "5.6 %",
        "flag": "NORMAL",
        "range": "< 5.7%",
        "lines": (),
    },
    {
        "title": "RANDOM BLOOD SUGAR (RBS) – Point-of-Care",
        "device": "ATC-POC-Glu-03 (Roche Accu-Chek) • Bluetooth • 21:32 IST",
        "raw": "RAW: Glu_Rand=108.0 mg/dL",
        "value": "108 mg/dL",
        "flag": "NORMAL",
        "range": "< 140 mg/dL",
        "lines": (),
    },
    {
        "title": "LIPID PROFILE – Point-of-Care",
        "device": "ATC-POC-LIP-05 (Dry Chemistry Multi-Panel) • USB-2 • 21:32 IST",
        "raw": "RAW: TC=178.4 | HDL=48.2 | LDL=102.1 | TG=140.3 mg/dL",
        "value": "",
        "flag": "",
        "range": "",
        "lines": (
            ("Total Cholesterol: 178 mg/dL", "Normal <200"),
            ("LDL: 102 mg/dL", "Normal <130"),
            ("HDL: 48 mg/dL", "Normal >40"),
            ("Triglycerides: 140 mg/dL", "Normal <150"),
        ),
    },
    {
        "title": "BLOOD PRESSURE (NIBP) – Vitals",
        "device": "ATC-BP-M410 (Omron Professional) • 21:31 IST",
        "raw": "RAW OUTPUT  Sys=120 | Dia=80 | MAP=93 | PR=72 bpm",
        "value": "120 / 80 mmHg",
        "flag": "NORMAL",
        "range": "Pulse: 72 bpm",
        "lines": (),
    },
    {
        "title": "BLOOD OXYGEN (SpO2) – Vitals",
        "device": "ATC-Oxi-S02 (Nellcor Optical Sensor) • 21:32 IST",
        "raw": "RAW OUTPUT  SpO2=98 % | PR=73 bpm | PI=4.2",
        "value": "98% SpO2",
        "flag": "NORMAL",
        "range": "Pulse: 73 bpm",
        "lines": (),
    },
)


def render_rmp_source(copy: dict[str, str | list[str]]) -> None:
    """Draw the Screen 14 workspace. The camera and microphone stay off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_header(copy)
    _render_nav(copy)
    _render_patient(copy)
    st.html(f"<p class='vx-rs-note'>{_esc(copy['rs_demo_note'])}</p>")
    left, mid, right = st.columns(3, gap="small")
    with left:
        _render_transcript(copy)
    with mid:
        _render_history(copy)
    with right:
        _render_labs(copy)
    _render_audit(copy)
    _maybe_dialog(copy)


def render_rmp_source_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 14 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(RMP_SOURCE_KEY_CAPABILITIES)}</p>")


def _render_header(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rs_header"):
        brand, person = st.columns([1.45, 1], vertical_alignment="center")
        with brand:
            mark, name = st.columns([0.14, 0.86], vertical_alignment="center")
            with mark:
                st.image(str(LOGO_PATH), width=42, alt="VINEXA")
            with name:
                st.html(
                    "<div class='vx-rs-name'>VINEXA<span class='vx-tm'>™</span> "
                    f"<span>{_esc(copy['rs_portal'])}</span></div>"
                    f"<div class='vx-rs-tag'>{_esc(copy['rs_network'])}</div>"
                )
        with person:
            photo, identity, bell = st.columns([0.16, 0.68, 0.16], vertical_alignment="center")
            with photo:
                with st.container(key="rs_avatar"):
                    st.image(str(DOCTOR_PATH), width=40, alt="")
            with identity:
                st.html(
                    "<div class='vx-rs-person'>"
                    f"<b>{_esc(copy['rs_clinician'])}</b>"
                    f"<span>{_esc(copy['rs_role'])}</span>"
                    "</div>"
                )
            with bell:
                st.markdown(":material/notifications:")
        st.html(f"<div class='vx-rs-clock'>{_esc(copy['rs_clock'])}</div>")


def _render_nav(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rs_nav"):
        queue, case, current, labs, audit = st.columns(5)
        with queue:
            if st.button(str(copy["rs_nav_queue"]), key="rs_nav_queue", width="stretch"):
                show_rmp_queue()
                st.rerun()
        with case:
            if st.button(str(copy["rs_nav_case"]), key="rs_nav_case", width="stretch"):
                st.session_state.rmp_source_dialog = "nav"
                st.rerun()
        with current:
            st.html(f"<div class='vx-rs-current'>{_esc(copy['rs_nav_current'])}</div>")
        with labs:
            if st.button(str(copy["rs_nav_labs"]), key="rs_nav_labs", width="stretch"):
                st.session_state.rmp_source_dialog = "nav"
                st.rerun()
        with audit:
            if st.button(str(copy["rs_nav_audit"]), key="rs_nav_audit", width="stretch"):
                st.session_state.rmp_source_dialog = "nav"
                st.rerun()


def _render_patient(copy: dict[str, str | list[str]]) -> None:
    st.html(
        "<div class='vx-rs-patient'>"
        f"<span>{_esc(copy['rs_patient'])}</span>"
        f"<b>{_esc(copy['rs_safety'])}</b>"
        "</div>"
    )


def _render_transcript(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rs_left"):
        st.html(f"<h2 class='vx-rs-col'>{_esc(copy['rs_left_title'])}</h2>")
        st.html(
            "<section class='vx-rs-card'>"
            f"<h3>{_esc(copy['rs_audio_title'])}</h3>"
            f"<p>{_esc(copy['rs_audio_id'])}</p>"
            f"<div class='vx-rs-wave'>{''.join(f'<i style=\"height:{height}%\"></i>' for height in _WAVE)}</div>"
            "</section>"
        )
        playing = bool(st.session_state.rmp_source_playing)
        label = copy["rs_pause"] if playing else copy["rs_play"]
        if st.button(str(label), key="rs_play", width="stretch"):
            st.session_state.rmp_source_playing = not playing
            st.rerun()
        if "rmp_source_position" not in st.session_state:
            st.session_state.rmp_source_position = 42
        position = st.slider(
            str(copy["rs_position"]),
            min_value=0,
            max_value=_AUDIO_SECONDS,
            key="rmp_source_position",
            label_visibility="collapsed",
        )
        st.html(
            "<p class='vx-rs-time'>"
            f"{_esc(_clock(int(position)))} / 1:38</p>"
            f"<p class='vx-rs-caption'>{_esc(copy['rs_audio_caption'])}</p>"
        )
        st.html(f"<h3 class='vx-rs-sub'>{_esc(copy['rs_verbatim'])}</h3>")
        cards = "".join(
            "<article class='vx-rs-turn'>"
            f"<b>{_esc(stamp)}</b><p>{_esc(text)}</p></article>"
            for stamp, text in _TURNS
        )
        st.html(cards)
        st.html(
            "<section class='vx-rs-card'>"
            f"<p><b>{_esc(copy['rs_stt'])}</b></p>"
            f"<p>{_esc(copy['rs_stt_meta'])}</p>"
            "</section>"
            f"<h3 class='vx-rs-sub'>{_esc(copy['rs_trail_title'])}</h3>"
            f"<ol class='vx-rs-trail'>{_trail(copy)}</ol>"
        )


def _render_history(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rs_mid"):
        st.html(
            f"<h2 class='vx-rs-col'>{_esc(copy['rs_mid_title'])}</h2>"
            f"<p class='vx-rs-caption'>{_esc(copy['rs_pathway'])}</p>"
            f"<h3 class='vx-rs-sub'>{_esc(copy['rs_chief'])}</h3>"
            f"{_rows(_CHIEF)}"
            f"<h3 class='vx-rs-sub'>{_esc(copy['rs_onset'])}</h3>"
            f"{_rows(_ONSET)}"
            f"<h3 class='vx-rs-sub'>{_esc(copy['rs_flags'])}</h3>"
            f"{_rows(_FLAGS)}"
            f"<h3 class='vx-rs-sub'>{_esc(copy['rs_pmh'])}</h3>"
            f"{_rows(_HISTORY)}"
        )


def _render_labs(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rs_right"):
        cards = "".join(_lab_card(lab) for lab in _LABS)
        st.html(
            f"<h2 class='vx-rs-col'>{_esc(copy['rs_right_title'])}</h2>"
            f"<p class='vx-rs-caption'>{_esc(copy['rs_labs_note'])}</p>"
            f"{cards}"
        )


def _render_audit(copy: dict[str, str | list[str]]) -> None:
    st.html(
        "<div class='vx-rs-audit'>"
        f"<span>{_esc(copy['rs_hash'])}</span>"
        f"<span>{_esc(copy['rs_logged'])}</span>"
        f"<span>{_esc(copy['rs_dpdp'])}</span>"
        f"<p>{_esc(copy['rs_preserve'])}</p>"
        "</div>"
    )
    photo, notes, proceed = st.columns(3)
    with photo:
        if st.button(str(copy["rs_photo"]), key="rs_photo", width="stretch"):
            st.session_state.rmp_source_dialog = "photo"
            st.rerun()
    with notes:
        if st.button(str(copy["rs_notes"]), key="rs_notes", width="stretch"):
            st.session_state.rmp_source_dialog = "notes"
            st.rerun()
    with proceed:
        if st.button(str(copy["rs_proceed"]), key="rs_proceed", width="stretch"):
            st.session_state.rmp_source_dialog = "proceed"
            st.rerun()


def _maybe_dialog(copy: dict[str, str | list[str]]) -> None:
    kind = str(st.session_state.get("rmp_source_dialog") or "")
    if kind == "photo":
        _open_photo(copy)
    elif kind == "notes":
        _open_notes(copy)
    elif kind == "proceed":
        _open_notice(str(copy["rs_proceed_title"]), str(copy["rs_proceed_body"]), copy, "rs_close_proceed")
    elif kind == "nav":
        _open_notice(str(copy["rs_nav_title"]), str(copy["rs_nav_body"]), copy, "rs_close_nav")


def _open_photo(copy: dict[str, str | list[str]]) -> None:
    @st.dialog(str(copy["rs_photo_title"]), width="medium", dismissible=False)
    def _dialog() -> None:
        st.image(str(PHOTO_PATH), width="stretch", alt="Demonstration forearm image")
        st.caption(str(copy["rs_photo_caption"]))
        if st.button(str(copy["rs_close"]), key="rs_close_photo"):
            st.session_state.rmp_source_dialog = ""
            st.rerun()

    _dialog()


def _open_notes(copy: dict[str, str | list[str]]) -> None:
    @st.dialog(str(copy["rs_notes_title"]), width="medium", dismissible=False)
    def _dialog() -> None:
        st.caption(str(copy["rs_notes_caption"]))
        with st.form("rs_notes_form", clear_on_submit=False, border=False):
            st.text_area(
                str(copy["rs_notes_label"]),
                key="rmp_source_notes",
                height=140,
            )
            if st.form_submit_button(str(copy["rs_close"]), width="content"):
                st.session_state.rmp_source_dialog = ""
                st.rerun()

    _dialog()


def _open_notice(title: str, body: str, copy: dict[str, str | list[str]], close_key: str) -> None:
    @st.dialog(title, width="medium", dismissible=False, icon=":material/info:")
    def _dialog() -> None:
        st.write(body)
        if st.button(str(copy["rs_close"]), key=close_key):
            st.session_state.rmp_source_dialog = ""
            st.rerun()

    _dialog()


def _rows(items: tuple[tuple[str, str, str], ...]) -> str:
    body = []
    for name, tone, extra in items:
        aside = f"<em>{_esc(extra)}</em>" if extra else ""
        body.append(
            "<li>"
            f"<span>{_esc(name)}</span>"
            f"<b class='is-{tone}'>{tone.upper()}</b>"
            f"{aside}</li>"
        )
    return f"<ul class='vx-rs-items'>{''.join(body)}</ul>"


def _lab_card(lab: dict[str, object]) -> str:
    lines = lab["lines"]
    if lines:
        detail = "".join(
            f"<p><b>{_esc(left)}</b> <i>{_esc(right)}</i></p>"
            for left, right in lines  # type: ignore[misc]
        )
        result = f"<div class='vx-rs-lines'>{detail}</div>"
    else:
        result = (
            "<div class='vx-rs-pair'>"
            f"<span>{_esc(lab['raw'])}</span>"
            f"<strong>{_esc(lab['value'])} <b>{_esc(lab['flag'])}</b></strong>"
            f"<i>{_esc(lab['range'])}</i>"
            "</div>"
        )
    raw = f"<p class='vx-rs-raw'>{_esc(lab['raw'])}</p>" if lines else ""
    return (
        "<article class='vx-rs-lab'>"
        f"<h3>{_esc(lab['title'])}</h3>"
        f"<p>{_esc(lab['device'])}</p>"
        f"{raw}{result}"
        "<p class='vx-rs-valid'>DEMONSTRATION VALIDATION</p>"
        "</article>"
    )


def _trail(copy: dict[str, str | list[str]]) -> str:
    return "".join(f"<li>{_esc(copy[key])}</li>" for key in ("rs_turn_1", "rs_turn_2", "rs_turn_3"))


def _clock(seconds: int) -> str:
    return f"{seconds // 60}:{seconds % 60:02d}"


def _esc(value: object) -> str:
    return html.escape(str(value))


_WAVE = (30, 55, 40, 80, 62, 90, 48, 70, 36, 84, 58, 44, 76, 50, 88, 42, 66, 38, 72, 54, 46, 82, 60, 34)
