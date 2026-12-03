"""Screen 12: RMP login and OIDC authentication.

The form only checks that the fields are filled in. It does not verify a
medical council, send a one-time code, or open a signed-in session.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

import streamlit as st

from components.copy import RMP_LOGIN_KEY_CAPABILITIES
from components.state import show_rmp_queue

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"

_LANGUAGES = ("English (IN)", "Telugu", "Hindi", "Tamil", "Kannada")
_COUNCILS = (
    "National Medical Commission",
    "Telangana State Medical Council",
    "Andhra Pradesh Medical Council",
    "Other",
)
_REGISTRATION = re.compile(r"^[A-Za-z0-9-]{4,20}$")
_EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def render_rmp_login(copy: dict[str, str | list[str]]) -> None:
    """Draw the Screen 12 login page. The camera stays off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    left, right = st.columns(2, gap="medium")
    with left:
        _render_brand(copy)
    with right:
        _render_gate(copy)
    st.html(f"<p class='vx-rm-foot'>{_esc(copy['rm_footer'])}</p>")
    _render_continue(copy)
    _maybe_dialog(copy)


def _render_continue(copy: dict[str, str | list[str]]) -> None:
    """Open Screen 13. The login form stays as it is."""
    if st.button(str(copy["rm_next"]), key="rq_from_login", width="stretch"):
        show_rmp_queue()
        st.rerun()
    st.html(f"<p class='vx-rm-foot'>{_esc(copy['rm_next_note'])}</p>")


def render_rmp_login_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 12 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(RMP_LOGIN_KEY_CAPABILITIES)}</p>")


def _render_brand(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rm_brand"):
        mark, name = st.columns([0.18, 0.82], vertical_alignment="center")
        with mark:
            st.image(str(LOGO_PATH), width=52, alt="VINEXA")
        with name:
            st.html(
                "<div class='vx-rm-name'>VINEXA<span class='vx-tm'>™</span></div>"
                f"<div class='vx-rm-kicker'>{_esc(copy['rm_portal'])}</div>"
                f"<div class='vx-rm-kicker'>{_esc(copy['rm_ecosystem'])}</div>"
            )
        items = "".join(
            f"<li>{_esc(copy[key])}</li>"
            for key in ("rm_secure_1", "rm_secure_2", "rm_secure_3", "rm_secure_4")
        )
        st.html(
            "<div class='vx-rm-brand'>"
            f"<h2>{_esc(copy['rm_headline'])}</h2>"
            f"<p>{_esc(copy['rm_support'])}</p>"
            "<section class='vx-rm-card'>"
            f"<h3>{_esc(copy['rm_secure_title'])}</h3>"
            f"<ul class='vx-rm-list'>{items}</ul>"
            f"<p><em>{_esc(copy['rm_secure_note'])}</em></p>"
            "</section>"
            f"<p class='vx-rm-nodes'>{_esc(copy['rm_nodes'])} "
            f"<em>{_esc(copy['rm_demo_status'])}</em></p>"
            "</div>"
        )


def _render_gate(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rm_gate"):
        _render_status(copy)
        st.html(
            f"<h2 class='vx-rm-gate'>{_esc(copy['rm_title'])}</h2>"
            f"<p class='vx-rm-sub'>{_esc(copy['rm_subtitle'])}</p>"
        )
        if st.button(str(copy["rm_sso"]), key="rm_sso", width="stretch"):
            st.session_state.rmp_dialog = "sso"
            st.rerun()
        st.html(
            "<div class='vx-rm-divider'>"
            f"<i></i><span>{_esc(copy['rm_divider'])}</span><i></i>"
            "</div>"
        )
        _render_form(copy)
        st.html(f"<p class='vx-rm-fine'>{_esc(copy['rm_notice'])}</p>")


def _render_status(copy: dict[str, str | list[str]]) -> None:
    status, version, language = st.columns([1.25, 0.7, 1], vertical_alignment="center")
    with status:
        st.html(
            "<p class='vx-rm-status'>"
            f"<b>{_esc(copy['rm_status'])}</b><br>"
            f"<span>{_esc(copy['rm_demo_status'])}</span></p>"
        )
    with version:
        st.html(f"<p class='vx-rm-version'>{_esc(copy['rm_version'])}</p>")
    with language:
        choice = st.selectbox(
            str(copy["rm_language_label"]),
            _LANGUAGES,
            key="rmp_gateway_language",
        )
    if choice != _LANGUAGES[0]:
        st.caption(str(copy["rm_language_note"]))


def _render_form(copy: dict[str, str | list[str]]) -> None:
    shown = bool(st.session_state.get("rmp_show_password"))
    councils = (str(copy["rm_council_placeholder"]),) + _COUNCILS
    with st.form("rmp_login_form", clear_on_submit=False):
        registration = st.text_input(str(copy["rm_reg_label"]), key="rmp_registration")
        council = st.selectbox(str(copy["rm_council_label"]), councils, key="rmp_council")
        st.caption(str(copy["rm_council_note"]))
        identity = st.text_input(str(copy["rm_identity_label"]), key="rmp_identity")
        password = st.text_input(
            str(copy["rm_password_label"]),
            key="rmp_password",
            type="default" if shown else "password",
        )
        st.html(
            "<aside class='vx-rm-2fa'>"
            f"<b>{_esc(copy['rm_2fa_title'])}</b>"
            f"<span>{_esc(copy['rm_2fa_body'])}</span>"
            "</aside>"
        )
        keep = st.checkbox(str(copy["rm_keep"]), key="rmp_keep")
        submitted = st.form_submit_button(
            str(copy["rm_submit"]),
            key="rm_submit",
            width="stretch",
        )
    show_col, forgot_col = st.columns(2)
    with show_col:
        label = copy["rm_hide"] if shown else copy["rm_show"]
        if st.button(str(label), key="rm_toggle_password"):
            st.session_state.rmp_show_password = not shown
            st.rerun()
    with forgot_col:
        if st.button(str(copy["rm_forgot"]), key="rm_forgot"):
            st.session_state.rmp_dialog = "forgot"
            st.rerun()
    if submitted:
        errors = _validate(copy, registration, council, identity, password)
        if errors:
            st.error(" ".join(errors))
        else:
            st.session_state.rmp_keep_logged_in = bool(keep)
            st.html(f"<p class='vx-rm-result'>{_esc(copy['rm_demo_signin'])}</p>")


def _validate(
    copy: dict[str, str | list[str]],
    registration: str,
    council: str,
    identity: str,
    password: str,
) -> list[str]:
    """Name the fields that are still missing. A complete form is not a login."""
    errors: list[str] = []
    number = registration.strip()
    if not number:
        errors.append(str(copy["rm_missing_reg"]))
    elif _REGISTRATION.fullmatch(number) is None:
        errors.append(str(copy["rm_bad_reg"]))
    if council == str(copy["rm_council_placeholder"]):
        errors.append(str(copy["rm_missing_council"]))
    who = identity.strip()
    if not who:
        errors.append(str(copy["rm_missing_identity"]))
    elif "@" in who and _EMAIL.fullmatch(who) is None:
        errors.append(str(copy["rm_bad_email"]))
    elif "@" not in who and len(who) < 3:
        errors.append(str(copy["rm_short_identity"]))
    secret = password.strip()
    if not secret:
        errors.append(str(copy["rm_missing_password"]))
    elif len(secret) < 8:
        errors.append(str(copy["rm_short_password"]))
    return errors


def _maybe_dialog(copy: dict[str, str | list[str]]) -> None:
    kind = str(st.session_state.get("rmp_dialog") or "")
    if kind == "sso":
        _open_notice(str(copy["rm_sso_title"]), str(copy["rm_sso_body"]), copy, "rm_close_sso")
    elif kind == "forgot":
        _open_notice(
            str(copy["rm_forgot_title"]),
            str(copy["rm_forgot_body"]),
            copy,
            "rm_close_forgot",
        )


def _open_notice(
    title: str,
    body: str,
    copy: dict[str, str | list[str]],
    close_key: str,
) -> None:
    @st.dialog(title, width="medium", dismissible=False, icon=":material/info:")
    def _dialog() -> None:
        st.write(body)
        if st.button(str(copy["rm_close"]), key=close_key):
            st.session_state.rmp_dialog = ""
            st.rerun()

    _dialog()


def _esc(value: object) -> str:
    return html.escape(str(value))
