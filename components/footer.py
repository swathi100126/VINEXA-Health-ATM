"""Bottom bar: privacy, doctor review, and emergency help."""

from __future__ import annotations

import streamlit as st


def render_footer(copy: dict[str, str | list[str]]) -> None:
    """Draw the footer. Emergency Assistance opens guidance, not treatment."""
    with st.container(key="footer_bar"):
        privacy, note, alert, action = st.columns(
            [1.05, 1.25, 1.35, 0.85],
            vertical_alignment="center",
        )
        with privacy:
            st.html(
                "<div class='vx-foot'>"
                f"{_LOCK}"
                "<div><strong>"
                f"{_esc(copy['privacy_title'])}</strong><br>"
                f"{_esc(copy['privacy_body'])}</div></div>"
            )
        with note:
            st.html(
                "<div class='vx-foot'>"
                f"{_SCOPE}"
                f"<div>{_esc(copy['rmp_note'])}</div></div>"
            )
        with alert:
            st.html(
                "<div class='vx-foot'>"
                f"{_ALERT}"
                f"<div>{_esc(copy['emergency_line'])}</div></div>"
            )
        with action:
            if st.button(
                f":material/emergency: {copy['emergency_button']}",
                key="emergency_assistance",
                width="stretch",
            ):
                open_emergency(copy)


def open_emergency(copy: dict[str, str | list[str]]) -> None:
    """Open the emergency guidance. It does not give treatment."""
    @st.dialog(str(copy["emergency_button"]), width="medium", icon=":material/emergency:")
    def _dialog() -> None:
        lines = copy["emergency_lines"]
        if isinstance(lines, list):
            for line in lines:
                st.write(line)
        if st.button(str(copy["close"]), key="close_emergency", width="stretch"):
            st.rerun()

    _dialog()


def _esc(value: object) -> str:
    import html

    return html.escape(str(value))


_LOCK = """
<svg class="vx-icon" viewBox="0 0 24 24" aria-hidden="true">
  <rect x="5" y="10" width="14" height="10" rx="2" fill="none" stroke="#1B8FD0" stroke-width="1.8"/>
  <path d="M8 10V8a4 4 0 0 1 8 0v2" fill="none" stroke="#1B8FD0" stroke-width="1.8"/>
</svg>
"""

_SCOPE = """
<svg class="vx-icon" viewBox="0 0 24 24" aria-hidden="true">
  <circle cx="12" cy="8" r="3" fill="none" stroke="#1B8FD0" stroke-width="1.8"/>
  <path d="M6 19c1.2-3 3.2-4.5 6-4.5S16.8 16 18 19" fill="none" stroke="#1B8FD0" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M8 12h8" stroke="#1B8FD0" stroke-width="1.8" stroke-linecap="round"/>
</svg>
"""

_ALERT = """
<svg class="vx-icon" viewBox="0 0 24 24" aria-hidden="true">
  <path d="M12 4 3 19h18L12 4z" fill="none" stroke="#F59E0B" stroke-width="1.8" stroke-linejoin="round"/>
  <path d="M12 10v4" stroke="#F59E0B" stroke-width="1.8" stroke-linecap="round"/>
  <circle cx="12" cy="16.5" r="0.8" fill="#F59E0B"/>
</svg>
"""
