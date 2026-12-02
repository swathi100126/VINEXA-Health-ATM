"""Top bar: screen label, brand, location, text size, audio, and operator help."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from components.state import change_font, toggle_audio

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"


def render_spec_heading() -> None:
    """Screen label from the design page. It stays in English."""
    left, right = st.columns([1.4, 1], vertical_alignment="center")
    with left:
        st.html(
            "<div class='vx-spec-kicker'>SCREEN 01 OF 16 • PATIENT KIOSK JOURNEY</div>"
            "<h2 class='vx-spec-title'>Welcome &amp; Language Selection</h2>"
        )
    with right:
        st.html(
            "<div class='vx-spec-right'>"
            "<span class='vx-spec-badge'>FR-001 • FR-006</span>"
            "<div class='vx-spec-name'>Entry &amp; Accessibility Shell</div>"
            "</div>"
        )


def render_spec_divider() -> None:
    """Navy line under the screen label, across the content width."""
    st.html("<div class='vx-spec-line' role='separator'></div>")


def render_header(copy: dict[str, str | list[str]]) -> None:
    """Draw the kiosk header. Buttons save their choice, then the page redraws."""
    audio_on = bool(st.session_state.audio_on)
    audio_state = str(copy["audio_on"] if audio_on else copy["audio_off"])
    speaker = ":material/volume_up:" if audio_on else ":material/volume_off:"

    with st.container(key="kiosk_header"):
        brand_col, tools_col = st.columns([1.15, 1], vertical_alignment="center")

        with brand_col:
            mark_col, name_col = st.columns([0.16, 0.84], vertical_alignment="center")
            with mark_col:
                st.image(str(LOGO_PATH), width=58, alt="VINEXA")
            with name_col:
                st.html(
                    "<div class='vx-name'>VINEXA<span class='vx-tm'>™</span></div>"
                    f"<div class='vx-tag'>{_esc(copy['tagline'])}</div>"
                )

        with tools_col:
            st.html(
                f"<div class='vx-site'>{_esc(copy['site'])}<br>{_esc(copy['kiosk'])}</div>"
            )
            with st.container(horizontal=True, vertical_alignment="center", gap="small"):
                if st.button(
                    "A−",
                    key="font_down",
                    help=str(copy["font_down_help"]),
                    disabled=int(st.session_state.font_step) <= 0,
                ):
                    change_font(-1)
                    st.rerun()
                if st.button(
                    "A+",
                    key="font_up",
                    help=str(copy["font_up_help"]),
                    disabled=int(st.session_state.font_step) >= 4,
                ):
                    change_font(1)
                    st.rerun()
                if st.button(
                    f"{speaker} {copy['audio_label']}: {audio_state}",
                    key="audio_toggle",
                ):
                    toggle_audio()
                    st.rerun()
                if st.button(
                    f":material/support_agent: {copy['operator_help']}",
                    key="operator_help",
                ):
                    _open_operator_help(copy)


def _open_operator_help(copy: dict[str, str | list[str]]) -> None:
    """Open the staff help box. The Groq check happens only here."""
    from backend.groq_client import groq_key_status

    status = groq_key_status()

    @st.dialog(str(copy["operator_help"]), width="medium", icon=":material/support_agent:")
    def _dialog() -> None:
        lines = copy["help_lines"]
        if isinstance(lines, list):
            for line in lines:
                st.write(line)
        if status["configured"]:
            st.success(str(status["message"]), title=str(copy["groq_title"]))
        else:
            st.warning(str(status["message"]), title=str(copy["groq_title"]))
        if st.button(str(copy["close"]), key="close_help", width="stretch"):
            st.rerun()

    _dialog()


def _esc(value: object) -> str:
    import html

    return html.escape(str(value))
