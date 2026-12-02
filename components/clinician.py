"""Screen 10: clinician review workspace.

The cases, vitals, photo judgement, and blood panel are demonstration
content. Nothing here signs a report, sends a referral, or starts a call.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import CLINICIAN_KEY_CAPABILITIES
from components.state import save_clinician_referral, save_clinician_signoff, show_admin

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"
DEMO_PHOTO = Path(__file__).resolve().parent.parent / "assets" / "demo_forearm.png"

_MAIN_CASE = "ATC-2026-1104"
_DECISIONS = ("confirm", "adjust", "specialist")
_REFERRALS = (
    "Dermatologist Follow-up (Non-Urgent)",
    "General Physician Review",
    "No referral",
)

_CASES = (
    {
        "id": "ATC-2026-1104",
        "who": "Karthik R. • 32M • Hyderabad",
        "complaint": "Rash & Pruritus • POC Blood Panel",
        "priority": "urgent",
        "priority_label": "URGENT REVIEW",
        "when": "14m ago | Kiosk: ATC-HYD-04",
        "pending": True,
        "session": "Session: VIN-78401-POC",
        "details": "Karthik R. | Age: 32 | Male | Language: Telugu & English | Kiosk: Oxygen Homes, Hyd",
        "symptoms": (
            "Intense itching, erythematous localized rash spreading on right "
            "forearm for 2 days. Mild fatigue, no chest pain, no respiratory "
            "distress, no fever."
        ),
        "vitals": "BP: 122/80 mmHg | Pulse: 72 bpm | SpO₂: 98% | Temp: 98.4°F (36.9°C)",
        "panel": True,
        "ai": True,
    },
    {
        "id": "ATC-2026-1102",
        "who": "45F • Fatigue & Vitals",
        "complaint": "Fatigue & Vitals",
        "priority": "routine",
        "priority_label": "ROUTINE",
        "when": "ROUTINE • 38m ago",
        "pending": True,
        "session": "",
        "details": "45F • Demonstration case • Fatigue & Vitals",
        "symptoms": "",
        "vitals": "",
        "panel": False,
        "ai": False,
    },
    {
        "id": "ATC-2026-1101",
        "who": "19M • Acute Dermatitis",
        "complaint": "Acute Dermatitis",
        "priority": "medium",
        "priority_label": "MEDIUM",
        "when": "MEDIUM • 52m ago",
        "pending": True,
        "session": "",
        "details": "19M • Demonstration case • Acute Dermatitis",
        "symptoms": "",
        "vitals": "",
        "panel": False,
        "ai": False,
    },
    {
        "id": "ATC-2026-1098",
        "who": "58F • Routine Screening",
        "complaint": "Routine Screening",
        "priority": "routine",
        "priority_label": "ROUTINE",
        "when": "ROUTINE • 1h ago",
        "pending": True,
        "session": "",
        "details": "58F • Demonstration case • Routine Screening",
        "symptoms": "",
        "vitals": "",
        "panel": False,
        "ai": False,
    },
    {
        "id": "ATC-2026-1095",
        "who": "28M • Fatigue & Glycemia",
        "complaint": "Fatigue & Glycemia",
        "priority": "routine",
        "priority_label": "ROUTINE",
        "when": "ROUTINE • 1.5h ago",
        "pending": True,
        "session": "",
        "details": "28M • Demonstration case • Fatigue & Glycemia",
        "symptoms": "",
        "vitals": "",
        "panel": False,
        "ai": False,
    },
)

_AUDIT = (
    (":material/verified_user:", "21:20 IST • Patient Consent Recorded (v1.2)"),
    (":material/photo_camera:", "21:24 IST • Kiosk Camera Photo Captured"),
    (":material/monitor_heart:", "21:26 IST • Vitals Ingested from Connected Hardware"),
    (":material/science:", "21:35 IST • POC Blood Panel Completed & Validated"),
    (":material/person:", "21:36 IST • Case Routed to Dr. V. Kumar (RMP Queue)"),
)

_LABS = (
    (
        "HEMOGLOBIN (Hb)",
        "13.8 g/dL",
        "13.5–17.5 g/dL • NORMAL",
        "Abbott Afinion / HemoCue POC • 21:35 IST",
    ),
    (
        "LIPID PROFILE",
        "Total Cholesterol: 178 mg/dL\nDesirable: less than 200\n"
        "LDL Cholesterol: 102 mg/dL\nOptimal: less than 100–129\n"
        "HDL Cholesterol: 48 mg/dL\nTriglycerides: 140 mg/dL\nNormal: less than 150",
        "",
        "Lipid Panel Multi-Parameter • 21:35 IST",
    ),
    (
        "HbA1c",
        "5.6%",
        "Less than 5.7% (Normal / Non-Diabetic)",
        "Siemens DCA POC Analyzer • 21:35 IST",
    ),
    (
        "RANDOM BLOOD SUGAR (RBS)",
        "108 mg/dL",
        "Less than 140 mg/dL (Euglycemic)",
        "Connected Glucose Biosensor • 21:34 IST",
    ),
)


def render_clinician(copy: dict[str, str | list[str]]) -> None:
    """Draw the Screen 10 dashboard. The camera stays off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _prepare_case_widgets()
    _render_header(copy)
    _render_tabs(copy)
    if str(st.session_state.clinician_tab) != "queue":
        st.info(str(copy["cp_placeholder"]))
    else:
        left, centre, right = st.columns([1.05, 1.7, 1.15], gap="medium")
        with left:
            _render_queue(copy)
        with centre:
            _render_case(copy)
        with right:
            _render_panel(copy)
            _render_audit(copy)
    _render_continue(copy)
    _maybe_dialog(copy)


def _render_continue(copy: dict[str, str | list[str]]) -> None:
    """Open Screen 11. The clinician review stays on this session."""
    if st.button(str(copy["cp_next"]), key="cp_next", width="stretch"):
        show_admin()
        st.rerun()
    st.html(f"<p class='vx-cp-note'>{_esc(copy['cp_next_note'])}</p>")


def render_clinician_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 10 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(CLINICIAN_KEY_CAPABILITIES)}</p>")


def _prepare_case_widgets() -> None:
    """Reset the decision boxes when the selected case changes, before they draw."""
    case_id = str(st.session_state.clinician_case)
    if str(st.session_state.get("clinician_decision_case") or "") == case_id:
        return
    st.session_state.clinician_decision_case = case_id
    st.session_state.clinician_decision = ""
    for key in _DECISIONS:
        st.session_state[f"cp_decision_{key}"] = False


def _choose_decision(chosen: str) -> None:
    """Keep only one clinician decision selected."""
    active = [key for key in _DECISIONS if st.session_state.get(f"cp_decision_{key}")]
    if len(active) > 1:
        previous = str(st.session_state.get("clinician_decision") or "")
        chosen = next((key for key in active if key != previous), chosen)
    elif active:
        chosen = active[0]
    else:
        chosen = ""
    st.session_state.clinician_decision = chosen
    for key in _DECISIONS:
        st.session_state[f"cp_decision_{key}"] = key == chosen


def _render_header(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="cp_header"):
        brand, person = st.columns([1.3, 1], vertical_alignment="center")
        with brand:
            mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
            with mark:
                st.image(str(LOGO_PATH), width=48, alt="VINEXA")
            with name:
                st.html(
                    "<div class='vx-cp-name'>VINEXA<span class='vx-tm'>™</span></div>"
                    f"<div class='vx-cp-tag'>{_esc(copy['cp_portal'])}</div>"
                    f"<div class='vx-cp-tag'>{_esc(copy['cp_ecosystem'])}</div>"
                )
        with person:
            bell, identity = st.columns([0.12, 0.88], vertical_alignment="center")
            with bell:
                st.markdown(":material/notifications:")
            with identity:
                st.html(
                    "<div class='vx-cp-person'>"
                    f"<b>{_esc(copy['cp_clinician'])}</b>"
                    f"<span>{_esc(copy['cp_role'])}</span>"
                    f"<span>{_esc(copy['cp_demo_account'])}</span>"
                    "</div>"
                )


def _render_tabs(copy: dict[str, str | list[str]]) -> None:
    tabs = (
        ("queue", ":material/inbox:", "cp_tab_queue"),
        ("completed", ":material/task_alt:", "cp_tab_done"),
        ("reports", ":material/description:", "cp_tab_reports"),
        ("poc", ":material/biotech:", "cp_tab_poc"),
        ("audit", ":material/history:", "cp_tab_audit"),
    )
    current = str(st.session_state.clinician_tab)
    with st.container(key="cp_tabbar"):
        columns = st.columns(5)
        for column, (tab_id, icon, label_key) in zip(columns, tabs):
            with column:
                if st.button(
                    f"{icon} {copy[label_key]}",
                    key=f"cp_tab_{tab_id}",
                    width="stretch",
                    type="primary" if current == tab_id else "secondary",
                ):
                    st.session_state.clinician_tab = tab_id
                    st.rerun()


def _render_queue(copy: dict[str, str | list[str]]) -> None:
    st.html(
        f"<h2 class='vx-cp-queue-title'>{_esc(copy['cp_queue_title'])}</h2>"
        f"<p class='vx-cp-note'>{_esc(copy['cp_queue_note'])}</p>"
    )
    choices = (
        ("all", "cp_filter_all"),
        ("urgent", "cp_filter_urgent"),
        ("pending", "cp_filter_pending"),
    )
    current = str(st.session_state.clinician_filter)
    with st.container(key="cp_filters"):
        filters = st.columns(3)
        for column, (filter_id, label_key) in zip(filters, choices):
            with column:
                if st.button(
                    str(copy[label_key]),
                    key=f"cp_filter_{filter_id}",
                    width="stretch",
                    type="primary" if current == filter_id else "secondary",
                ):
                    st.session_state.clinician_filter = filter_id
                    st.rerun()
    st.text_input(
        str(copy["cp_search"]),
        key="clinician_query",
        placeholder=str(copy["cp_search"]),
        label_visibility="collapsed",
    )
    query = str(st.session_state.get("clinician_query") or "").strip().lower()
    selected = str(st.session_state.clinician_case)
    visible = [case for case in _CASES if _matches(case, current, query)]
    if selected and all(case["id"] != selected for case in visible):
        st.caption(str(copy["cp_hidden"]))
    for case in visible:
        priority = str(case["priority"])
        state = "on" if case["id"] == selected else "off"
        who = str(case["who"])
        complaint = str(case["complaint"])
        label_line = str(case["priority_label"])
        when = str(case["when"])
        lines = [f"PATIENT #{case['id']}", who]
        if complaint and complaint not in who:
            lines.append(complaint)
        if label_line and label_line not in when:
            lines.append(label_line)
        lines.append(when)
        with st.container(key=f"cp_card_{priority}_{case['id']}_{state}"):
            if st.button(
                "\n".join(lines),
                key=f"cp_open_{case['id']}",
                width="stretch",
            ):
                st.session_state.clinician_case = str(case["id"])
                st.rerun()


def _render_case(copy: dict[str, str | list[str]]) -> None:
    case = _selected_case()
    session = str(case["session"]) or str(copy["cp_session_demo"])
    symptoms = str(case["symptoms"]) or str(copy["cp_no_symptoms"])
    vitals = str(case["vitals"]) or str(copy["cp_no_vitals"])
    st.html(
        "<section class='vx-cp-review'>"
        f"<div class='vx-cp-review-top'><h2>CASE REVIEW: PATIENT #{_esc(case['id'])}</h2>"
        f"<span>{_esc(session)}</span></div>"
        f"<p>{_esc(case['details'])}</p>"
        f"<h3>{_esc(copy['cp_reported'])}</h3>"
        f"<blockquote>{_esc(symptoms)}</blockquote>"
        f"<h3>{_esc(copy['cp_vitals'])} <b>{_esc(copy['cp_demo_data'])}</b></h3>"
        f"<p>{_esc(vitals)}</p>"
        "</section>"
    )
    photo_col, ai_col = st.columns(2, gap="small")
    with photo_col:
        _render_photo(copy, str(case["id"]))
    with ai_col:
        _render_ai(copy, bool(case["ai"]))
    _render_decision(copy, str(case["id"]))


def _render_photo(copy: dict[str, str | list[str]], case_id: str) -> None:
    st.html(f"<h3 class='vx-cp-sub'>{_esc(copy['cp_photo_title'])}</h3>")
    photo = bytes(st.session_state.get("rash_photo_bytes") or b"")
    consented = case_id == _MAIN_CASE and bool(photo) and _photo_allowed()
    if consented:
        st.image(photo, width="stretch")
        st.caption(str(copy["cp_photo_consent"]))
    else:
        st.image(str(DEMO_PHOTO), width="stretch")
        st.caption(str(copy["cp_photo_demo"]))
        st.caption(f"{copy['cp_photo_line']} {copy['cp_photo_line_note']}")


def _render_ai(copy: dict[str, str | list[str]], show_reference: bool) -> None:
    if not show_reference:
        st.html(
            "<section class='vx-cp-ai'>"
            f"<h3>{_esc(copy['cp_ai_title'])}</h3>"
            f"<p class='vx-cp-ai-brand'>{_esc(copy['cp_ai_brand'])}</p>"
            f"<p>{_esc(copy['cp_ai_none'])}</p>"
            f"<p class='vx-cp-warn'>{_esc(copy['cp_ai_warning'])}</p>"
            "</section>"
        )
        return
    st.html(
        "<section class='vx-cp-ai'>"
        f"<h3>{_esc(copy['cp_ai_title'])}</h3>"
        f"<p class='vx-cp-ai-brand'>{_esc(copy['cp_ai_brand'])}</p>"
        f"<p class='vx-cp-note'>{_esc(copy['cp_ai_demo'])}</p>"
        f"<p><b>{_esc(copy['cp_ai_category'])}</b><br>{_esc(copy['cp_ai_confidence'])}</p>"
        "<div class='vx-cp-bar' aria-hidden='true'><span style='width:84%'></span></div>"
        f"<h4>{_esc(copy['cp_ai_findings_label'])}</h4>"
        f"<p>{_esc(copy['cp_ai_findings'])}</p>"
        f"<p class='vx-cp-warn'>{_esc(copy['cp_ai_warning'])}</p>"
        "</section>"
    )


def _render_decision(copy: dict[str, str | list[str]], case_id: str) -> None:
    st.html(f"<h3 class='vx-cp-sub'>{_esc(copy['cp_decision_title'])}</h3>")
    labels = {
        "confirm": str(copy["cp_choice_confirm"]),
        "adjust": str(copy["cp_choice_adjust"]),
        "specialist": str(copy["cp_choice_specialist"]),
    }
    columns = st.columns(3)
    for column, key in zip(columns, _DECISIONS):
        with column:
            st.checkbox(
                labels[key],
                key=f"cp_decision_{key}",
                on_change=_choose_decision,
                args=(key,),
            )
    note_key = f"cp_notes_{case_id}"
    if note_key not in st.session_state:
        st.session_state[note_key] = (
            str(copy["cp_sample_notes"]) if case_id == _MAIN_CASE else ""
        )
    st.text_area(str(copy["cp_notes_label"]), key=note_key, height=140)
    st.caption(str(copy["cp_notes_note"]))
    st.selectbox(
        str(copy["cp_referral_label"]),
        _REFERRALS,
        key="clinician_referral",
    )
    escalate_col, refer_col, approve_col = st.columns(3)
    with escalate_col:
        if st.button(str(copy["cp_escalate"]), key="cp_escalate", width="stretch"):
            st.session_state.clinician_dialog = "escalate"
            st.rerun()
    with refer_col:
        if st.button(str(copy["cp_refer"]), key="cp_refer", width="stretch"):
            st.session_state.clinician_dialog = "refer"
            st.rerun()
    with approve_col:
        if st.button(
            str(copy["cp_approve"]),
            key="cp_approve",
            width="stretch",
            type="primary",
        ):
            st.session_state.clinician_dialog = "approve"
            st.rerun()
    referral = st.session_state.get("clinician_referral_record")
    if isinstance(referral, dict) and referral.get("case_id") == case_id:
        st.caption(
            f"Referral stored for this session only: {referral.get('destination')} • "
            f"{referral.get('clinician')} • {referral.get('entered_at')}. Not sent."
        )
    signoff = st.session_state.get("clinician_signoff")
    if isinstance(signoff, dict) and signoff.get("case_id") == case_id:
        st.warning(
            f"{signoff.get('label')} • {signoff.get('clinician')} • "
            f"{signoff.get('entered_at')}. {signoff.get('message')}"
        )


def _render_panel(copy: dict[str, str | list[str]]) -> None:
    case = _selected_case()
    st.html(
        "<section class='vx-cp-panel-head'>"
        f"<h2>{_esc(copy['cp_panel_title'])}</h2>"
        f"<b>{_esc(copy['cp_demo_status'])}</b>"
        "</section>"
    )
    if not case["panel"]:
        st.html(f"<p class='vx-cp-note'>{_esc(copy['cp_panel_empty'])}</p>")
        return
    cards = []
    for title, value, reference, source in _LABS:
        shown = _esc(value).replace("\n", "<br>")
        body = f"<strong>{shown}</strong>"
        if reference:
            body += f"<span>{_esc(reference)}</span>"
        cards.append(
            "<article class='vx-cp-lab'>"
            f"<h3>{_esc(title)} <b>{_esc(copy['cp_demo_data'])}</b></h3>"
            f"{body}<small>{_esc(source)}</small>"
            "</article>"
        )
    st.html("".join(cards))


def _render_audit(copy: dict[str, str | list[str]]) -> None:
    extra = list(st.session_state.get("clinician_audit_extra") or [])
    lines = [f"{icon} {line}" for icon, line in _AUDIT]
    lines.extend(f":material/circle: {line}" for line in extra)
    with st.container(key="cp_audit"):
        st.html(
            "<section class='vx-cp-audit'>"
            f"<h2>{_esc(copy['cp_audit_title'])}</h2>"
            f"<p>{_esc(copy['cp_audit_note'])}</p>"
            "</section>"
        )
        st.markdown("\n\n".join(lines))


def _maybe_dialog(copy: dict[str, str | list[str]]) -> None:
    kind = str(st.session_state.get("clinician_dialog") or "")
    if kind == "escalate":
        _open_info_dialog(str(copy["cp_escalate_title"]), str(copy["cp_escalate_body"]), copy)
    elif kind == "refer":
        _open_refer_dialog(copy)
    elif kind == "approve":
        _open_approve_dialog(copy)


def _open_info_dialog(title: str, body: str, copy: dict[str, str | list[str]]) -> None:
    @st.dialog(title, width="medium", dismissible=False, icon=":material/info:")
    def _dialog() -> None:
        st.write(body)
        if st.button(str(copy["cp_close"]), key="cp_close_info"):
            st.session_state.clinician_dialog = ""
            st.rerun()

    _dialog()


def _open_refer_dialog(copy: dict[str, str | list[str]]) -> None:
    case_id = str(st.session_state.clinician_case)
    destination = str(st.session_state.get("clinician_referral") or _REFERRALS[0])

    @st.dialog(
        str(copy["cp_refer_title"]),
        width="medium",
        dismissible=False,
        icon=":material/forward_to_inbox:",
    )
    def _dialog() -> None:
        st.write(str(copy["cp_refer_body"]))
        st.write(f"PATIENT #{case_id}")
        st.write(destination)
        confirm_col, close_col = st.columns(2)
        with confirm_col:
            if st.button(str(copy["cp_refer_confirm"]), key="cp_refer_confirm", type="primary"):
                save_clinician_referral(case_id, destination)
                st.session_state.clinician_dialog = ""
                st.rerun()
        with close_col:
            if st.button(str(copy["cp_close"]), key="cp_close_refer"):
                st.session_state.clinician_dialog = ""
                st.rerun()

    _dialog()


def _open_approve_dialog(copy: dict[str, str | list[str]]) -> None:
    case_id = str(st.session_state.clinician_case)
    decision = str(st.session_state.get("clinician_decision") or "")
    notes = str(st.session_state.get(f"cp_notes_{case_id}") or "")

    @st.dialog(
        str(copy["cp_approve_title"]),
        width="medium",
        dismissible=False,
        icon=":material/draw:",
    )
    def _dialog() -> None:
        st.write(str(copy["cp_approve_body"]))
        st.write(f"PATIENT #{case_id}")
        st.write(f"Decision: {decision or 'None selected'}")
        st.checkbox(str(copy["cp_approve_check"]), key="cp_approve_attest")
        confirm_col, close_col = st.columns(2)
        with confirm_col:
            if st.button(str(copy["cp_approve_button"]), key="cp_approve_confirm", type="primary"):
                error = save_clinician_signoff(
                    case_id,
                    decision,
                    notes,
                    bool(st.session_state.get("cp_approve_attest")),
                )
                if error:
                    st.error(error)
                else:
                    st.session_state.clinician_dialog = ""
                    st.rerun()
        with close_col:
            if st.button(str(copy["cp_close"]), key="cp_close_approve"):
                st.session_state.clinician_dialog = ""
                st.rerun()

    _dialog()


def _selected_case() -> dict[str, object]:
    case_id = str(st.session_state.clinician_case)
    for case in _CASES:
        if case["id"] == case_id:
            return case
    return _CASES[0]


def _matches(case: dict[str, object], filter_id: str, query: str) -> bool:
    if filter_id == "urgent" and case["priority"] != "urgent":
        return False
    if filter_id == "pending" and not case["pending"]:
        return False
    if not query:
        return True
    haystack = " ".join(
        str(case[key]) for key in ("id", "who", "complaint", "priority_label")
    ).lower()
    return query in haystack


def _photo_allowed() -> bool:
    if "photo_authorized" in st.session_state:
        return bool(st.session_state.photo_authorized)
    return bool(st.session_state.get("photo_authorized_saved", False))


def _esc(value: object) -> str:
    return html.escape(str(value))
