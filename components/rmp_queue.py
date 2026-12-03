"""Screen 13: RMP case triage and priority review queue.

The eighteen rows are fictional sample records for this demonstration.
Nothing here opens a case, starts an emergency session, or sends a referral.
"""

from __future__ import annotations

import html
from datetime import datetime, timedelta, timezone
from pathlib import Path

import streamlit as st

from components.copy import RMP_QUEUE_KEY_CAPABILITIES

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"
DOCTOR_PATH = Path(__file__).resolve().parent.parent / "assets" / "doctor_avatar.png"

_IST = timezone(timedelta(hours=5, minutes=30))
_DESIGN_CLOCK = "01 Dec 2026, 21:50 IST"
_PAGE_SIZE = 6
_WIDTHS = [1.28, 1.42, 1.32, 1.08, 1.16, 0.78, 1.05, 1.18]
_KIOSKS = (
    "Oxygen Homes",
    "LB Nagar Node",
    "Pragathinagar Node",
    "Anakapalle Node",
    "Kukatpally Node",
)
_TABS = (
    ("all", "format_list_bulleted", "rq_tab_all"),
    ("priority", "local_fire_department", "rq_tab_priority"),
    ("awaiting", "schedule", "rq_tab_awaiting"),
    ("referred", "arrow_outward", "rq_tab_referred"),
)
_COLUMNS = (
    "rq_col_patient",
    "rq_col_complaint",
    "rq_col_flags",
    "rq_col_vitals",
    "rq_col_urgency",
    "rq_col_wait",
    "rq_col_status",
    "rq_col_action",
)
_URGENCY_ICON = {
    "priority": "local_fire_department",
    "critical": "warning",
    "high": "priority_high",
    "awaiting": "schedule",
    "referred": "arrow_outward",
}
_ACTION_LABEL = {
    "review": "rq_open_review",
    "emergency": "rq_open_emergency",
    "referral": "rq_open_referral",
}
_ACTION_TITLE = {
    "review": "rq_dialog_review_title",
    "emergency": "rq_dialog_emergency_title",
    "referral": "rq_dialog_referral_title",
}
_ACTION_BODY = {
    "review": "rq_dialog_review",
    "emergency": "rq_dialog_emergency",
    "referral": "rq_dialog_referral",
}


def _row(
    rank: int,
    case_id: str,
    name: str,
    demo: str,
    kiosk: str,
    complaint: str,
    flags: tuple[tuple[str, str], ...],
    flag_note: str,
    vitals: tuple[tuple[str, str], ...],
    urgency: str,
    group: str,
    label: str,
    urgency_note: str,
    wait_minutes: int,
    wait_label: str,
    status: tuple[str, str],
    action: str,
) -> dict[str, object]:
    return {
        "rank": rank,
        "id": case_id,
        "name": name,
        "demo": demo,
        "kiosk": kiosk,
        "complaint": complaint,
        "flags": [{"text": text, "tone": tone} for text, tone in flags],
        "flag_note": flag_note,
        "vitals": [{"text": text, "tone": tone} for text, tone in vitals],
        "urgency": urgency,
        "group": group,
        "urgency_label": label,
        "urgency_note": urgency_note,
        "wait_minutes": wait_minutes,
        "wait_label": wait_label,
        "status": status,
        "action": action,
    }


_CASES = (
    _row(
        1, "ATC-2026-1104", "Karthik R.", "32M", "Oxygen Homes",
        "Acute rash on forearm (2 days), intense pruritus, localized erythema. No respiratory distress.",
        (
            ("Hb: 13.8 g/dL (Normal)", "ok"),
            ("RBS: 108 mg/dL (Normal)", "ok"),
            ("Lipids: 178 mg/dL (Normal)", "ok"),
        ),
        "POC Verified",
        (
            ("BP: 122/80 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.4°F", "ok"),
        ),
        "priority", "priority", "PRIORITY ESCALATED", "",
        14, "14 mins ago",
        ("Awaiting RMP Review", "Visual Photo Attached"),
        "review",
    ),
    _row(
        2, "ATC-2026-1108", "Anil K.", "54M", "LB Nagar Node",
        "Substernal chest tightness, mild dyspnea, nausea. Suspended routine testing.",
        (
            ("RBS: 164 mg/dL (Elevated)", "warn"),
            ("Hb: 14.2 g/dL (Normal)", "ok"),
            ("Troponin: Trace (Pending)", "muted"),
        ),
        "",
        (
            ("BP: 148/92 mmHg", "warn"),
            ("SpO2: 94%", "ok"),
            ("Temp: 98.2°F", "ok"),
        ),
        "critical", "priority", "CRITICAL ESCALATED", "",
        8, "8 mins ago",
        ("Emergency Stop Activated", "Tele-RMP Connected"),
        "emergency",
    ),
    _row(
        3, "ATC-2026-1106", "Sita M.", "61F", "Pragathinagar Node",
        "Sudden onset dizziness, severe headache. History of hypertension.",
        (
            ("RBS: 112 mg/dL", "ok"),
            ("Hb: 12.1 g/dL", "ok"),
            ("Lipids: 210 mg/dL (Borderline)", "warn"),
        ),
        "Validated",
        (
            ("BP: 178/102 mmHg", "warn"),
            ("SpO2: 97%", "ok"),
            ("Temp: 98.6°F", "ok"),
        ),
        "high", "priority", "HIGH PRIORITY", "",
        11, "11 mins ago",
        ("Hypertensive Alert", "Awaiting Triage"),
        "review",
    ),
    _row(
        4, "ATC-2026-1102", "Priya S.", "45F", "Oxygen Homes",
        "Routine metabolic screening, chronic fatigue, mild joint pain.",
        (
            ("HbA1c: 5.6% (Normal)", "ok"),
            ("RBS: 102 mg/dL", "ok"),
            ("Total Chol: 186 mg/dL", "ok"),
            ("Hb: 11.8 g/dL", "ok"),
        ),
        "",
        (
            ("BP: 118/76 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.4°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        38, "38 mins ago",
        ("Vitals & POC Complete", "Complete History"),
        "review",
    ),
    _row(
        5, "ATC-2026-1101", "Rahul V.", "19M", "Anakapalle Node",
        "Acute contact dermatitis (localized skin rash on wrist), pruritus.",
        (
            ("Hb: 14.5 g/dL", "ok"),
            ("RBS: 94 mg/dL", "ok"),
            ("POC Panel: Normal", "ok"),
        ),
        "",
        (
            ("BP: 120/80 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.3°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        52, "52 mins ago",
        ("Photo Captured", "AI Visual Suggestion: Dermatitis"),
        "review",
    ),
    _row(
        6, "ATC-2026-1098", "Lakshmi N.", "58F", "LB Nagar Node",
        "Follow-up screening post-consultation, hyperglycemia check.",
        (
            ("HbA1c: 6.8% (Elevated)", "warn"),
            ("RBS: 152 mg/dL (Elevated)", "warn"),
            ("Total Chol: 196 mg/dL", "ok"),
        ),
        "",
        (
            ("BP: 132/84 mmHg", "ok"),
            ("SpO2: 97%", "ok"),
            ("Temp: 98.5°F", "ok"),
        ),
        "referred", "referred", "REFERRED", "Dermatology / Endo",
        72, "1 hr 12 mins ago",
        ("Referred to Dr. Avinash B.", "Pending Notes"),
        "referral",
    ),
    _row(
        7, "ATC-2026-1096", "Meera P.", "41F", "Kukatpally Node",
        "Persistent fatigue and afternoon headache for one week. No chest pain.",
        (
            ("Hb: 12.4 g/dL (Normal)", "ok"),
            ("RBS: 118 mg/dL (Normal)", "ok"),
            ("HbA1c: 5.4% (Normal)", "ok"),
        ),
        "",
        (
            ("BP: 124/78 mmHg", "ok"),
            ("SpO2: 98%", "ok"),
            ("Temp: 98.2°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        22, "22 mins ago",
        ("Vitals Complete", "History Attached"),
        "review",
    ),
    _row(
        8, "ATC-2026-1094", "Arjun D.", "27M", "Oxygen Homes",
        "Dry cough for three days. No breathlessness.",
        (
            ("Hb: 15.1 g/dL (Normal)", "ok"),
            ("RBS: 96 mg/dL (Normal)", "ok"),
        ),
        "POC Panel Normal",
        (
            ("BP: 118/74 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.6°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        6, "6 mins ago",
        ("Awaiting RMP Review", "POC Panel Normal"),
        "review",
    ),
    _row(
        9, "ATC-2026-1092", "Fatima S.", "36F", "LB Nagar Node",
        "Follow-up for migraine. Light sensitivity, no fever.",
        (
            ("RBS: 109 mg/dL (Normal)", "ok"),
            ("Hb: 11.6 g/dL (Normal)", "ok"),
        ),
        "",
        (
            ("BP: 128/82 mmHg", "ok"),
            ("SpO2: 98%", "ok"),
            ("Temp: 98.4°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        44, "44 mins ago",
        ("Complete History", "No Photo"),
        "review",
    ),
    _row(
        10, "ATC-2026-1090", "Venkat R.", "63M", "Pragathinagar Node",
        "Routine blood pressure recheck. Known hypertension, no chest pain.",
        (
            ("RBS: 131 mg/dL", "ok"),
            ("Hb: 13.2 g/dL (Normal)", "ok"),
            ("Lipids: 188 mg/dL (Normal)", "ok"),
        ),
        "",
        (
            ("BP: 146/88 mmHg", "warn"),
            ("SpO2: 96%", "ok"),
            ("Temp: 98.1°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        19, "19 mins ago",
        ("Hypertensive Recheck", "Awaiting Triage"),
        "review",
    ),
    _row(
        11, "ATC-2026-1088", "Divya K.", "29F", "Anakapalle Node",
        "Itchy patch on the left ankle for four days.",
        (
            ("Hb: 13.0 g/dL (Normal)", "ok"),
            ("RBS: 101 mg/dL (Normal)", "ok"),
        ),
        "POC Panel Normal",
        (
            ("BP: 110/70 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.4°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        67, "1 hr 7 mins ago",
        ("Photo Captured", "Awaiting Review"),
        "review",
    ),
    _row(
        12, "ATC-2026-1086", "Suresh B.", "52M", "Kukatpally Node",
        "Knee pain after a long walk. No swelling reported.",
        (
            ("RBS: 142 mg/dL (Elevated)", "warn"),
            ("Hb: 14.0 g/dL (Normal)", "ok"),
        ),
        "",
        (
            ("BP: 136/86 mmHg", "ok"),
            ("SpO2: 97%", "ok"),
            ("Temp: 98.6°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        5, "5 mins ago",
        ("Vitals Complete", "POC Flagged"),
        "review",
    ),
    _row(
        13, "ATC-2026-1084", "Nalini T.", "70F", "Oxygen Homes",
        "Annual metabolic screening. Mild tiredness.",
        (
            ("HbA1c: 5.9% (Normal)", "ok"),
            ("RBS: 121 mg/dL", "ok"),
            ("Total Chol: 204 mg/dL (Borderline)", "warn"),
            ("Hb: 12.0 g/dL", "ok"),
        ),
        "",
        (
            ("BP: 130/80 mmHg", "ok"),
            ("SpO2: 96%", "ok"),
            ("Temp: 98.0°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        90, "1 hr 30 mins ago",
        ("Vitals & POC Complete", "Complete History"),
        "review",
    ),
    _row(
        14, "ATC-2026-1082", "Imran H.", "33M", "LB Nagar Node",
        "Brief dizziness on standing. No chest pain, no collapse.",
        (
            ("Hb: 14.8 g/dL (Normal)", "ok"),
            ("RBS: 99 mg/dL (Normal)", "ok"),
        ),
        "",
        (
            ("BP: 108/68 mmHg", "ok"),
            ("SpO2: 98%", "ok"),
            ("Temp: 98.5°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        33, "33 mins ago",
        ("Awaiting RMP Review", "History Attached"),
        "review",
    ),
    _row(
        15, "ATC-2026-1080", "Kavya L.", "24F", "Pragathinagar Node",
        "Localized rash on the neck after new soap. Mild itch.",
        (
            ("Hb: 12.8 g/dL (Normal)", "ok"),
            ("RBS: 92 mg/dL (Normal)", "ok"),
        ),
        "POC Verified",
        (
            ("BP: 112/72 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.3°F", "ok"),
        ),
        "awaiting", "awaiting", "AWAITING REVIEW", "",
        15, "15 mins ago",
        ("Photo Captured", "AI Visual Suggestion: Irritant rash"),
        "review",
    ),
    _row(
        16, "ATC-2026-1078", "Ramesh G.", "48M", "Anakapalle Node",
        "Exertional chest discomfort, now settled. ECG not available at the kiosk.",
        (
            ("RBS: 118 mg/dL", "ok"),
            ("Hb: 13.6 g/dL (Normal)", "ok"),
            ("Troponin: Pending", "muted"),
        ),
        "",
        (
            ("BP: 138/88 mmHg", "ok"),
            ("SpO2: 97%", "ok"),
            ("Temp: 98.4°F", "ok"),
        ),
        "referred", "referred", "REFERRED", "Cardiology",
        120, "2 hr ago",
        ("Referred to Dr. Neha S.", "Pending Notes"),
        "referral",
    ),
    _row(
        17, "ATC-2026-1076", "Swathi P.", "55F", "Kukatpally Node",
        "Raised sugars on repeat screening. No acute symptoms.",
        (
            ("HbA1c: 7.1% (Elevated)", "warn"),
            ("RBS: 168 mg/dL (Elevated)", "warn"),
            ("Total Chol: 188 mg/dL", "ok"),
        ),
        "",
        (
            ("BP: 134/84 mmHg", "ok"),
            ("SpO2: 98%", "ok"),
            ("Temp: 98.6°F", "ok"),
        ),
        "referred", "referred", "REFERRED", "Endocrinology",
        80, "1 hr 20 mins ago",
        ("Referred to Dr. Avinash B.", "Pending Notes"),
        "referral",
    ),
    _row(
        18, "ATC-2026-1074", "Joseph M.", "39M", "Oxygen Homes",
        "Recurrent forearm rash after the first kiosk visit.",
        (
            ("Hb: 14.1 g/dL (Normal)", "ok"),
            ("RBS: 104 mg/dL (Normal)", "ok"),
        ),
        "POC Panel Normal",
        (
            ("BP: 122/78 mmHg", "ok"),
            ("SpO2: 99%", "ok"),
            ("Temp: 98.4°F", "ok"),
        ),
        "referred", "referred", "REFERRED", "Dermatology",
        100, "1 hr 40 mins ago",
        ("Referred to Dr. Latha M.", "Photo Attached"),
        "referral",
    ),
)


def render_rmp_queue(copy: dict[str, str | list[str]]) -> None:
    """Draw the Screen 13 queue. The camera stays off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_header(copy)
    _render_controls(copy)
    rows = _visible_rows(copy)
    _clamp_page(len(rows))
    _render_table(copy, rows)
    _render_footer(copy, rows)
    _maybe_dialog(copy)


def render_rmp_queue_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 13 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(RMP_QUEUE_KEY_CAPABILITIES)}</p>")


def _render_header(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="rq_header"):
        brand, stats, person = st.columns([1.35, 1.15, 1.15], vertical_alignment="center")
        with brand:
            mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
            with mark:
                st.image(str(LOGO_PATH), width=46, alt="VINEXA")
            with name:
                st.html(
                    "<div class='vx-rq-name'>VINEXA<span class='vx-tm'>™</span></div>"
                    f"<div class='vx-rq-tag'>{_esc(copy['rq_portal'])}</div>"
                    f"<div class='vx-rq-tag'>{_esc(copy['rq_network'])}</div>"
                )
        with stats:
            st.html(
                "<div class='vx-rq-stats'>"
                f"<span class='vx-rq-pill'>{_esc(copy['rq_pill'])}</span>"
                f"<span class='vx-rq-demo'>{_esc(copy['rq_demo'])}</span>"
                "</div>"
            )
        with person:
            photo, identity, bell = st.columns([0.22, 0.62, 0.16], vertical_alignment="center")
            with photo:
                with st.container(key="rq_avatar"):
                    st.image(str(DOCTOR_PATH), width=44, alt="")
            with identity:
                st.html(
                    "<div class='vx-rq-person'>"
                    f"<b>{_esc(copy['rq_clinician'])}</b>"
                    f"<span>{_esc(copy['rq_role'])}</span>"
                    "</div>"
                )
            with bell:
                st.markdown(":material/notifications:")
    clock = str(st.session_state.rmp_queue_refreshed_at or _DESIGN_CLOCK)
    st.html(
        "<div class='vx-rq-clock'>"
        f"<span>{_esc(clock)}</span>"
        f"<span class='vx-rq-demo'>{_esc(copy['rq_demo'])}</span>"
        "</div>"
    )


def _render_controls(copy: dict[str, str | list[str]]) -> None:
    current = str(st.session_state.rmp_queue_tab)
    with st.container(key="rq_toolbar"):
        tabs, tools = st.columns([1.15, 1.55], vertical_alignment="bottom")
        with tools:
            search, sort, node, refresh = st.columns(
                [1.3, 1.05, 1.1, 1.2],
                vertical_alignment="bottom",
            )
            with search:
                st.text_input(
                    str(copy["rq_search"]),
                    key="rmp_queue_query",
                    placeholder=str(copy["rq_search"]),
                    label_visibility="collapsed",
                    on_change=_reset_page,
                )
            with sort:
                st.selectbox(
                    str(copy["rq_sort_label"]),
                    (str(copy["rq_sort_longest"]), str(copy["rq_sort_shortest"])),
                    key="rmp_queue_sort",
                    on_change=_apply_sort,
                )
            with node:
                st.selectbox(
                    str(copy["rq_kiosk_label"]),
                    (str(copy["rq_kiosk_all"]), *_KIOSKS),
                    key="rmp_queue_kiosk",
                    on_change=_reset_page,
                )
            with refresh:
                if st.button(
                    f":material/refresh: {copy['rq_refresh']}",
                    key="rq_refresh",
                    width="stretch",
                ):
                    _refresh()
                    st.rerun()
        query = str(st.session_state.get("rmp_queue_query") or "")
        kiosk = str(st.session_state.get("rmp_queue_kiosk") or copy["rq_kiosk_all"])
        counts = _counts(query, kiosk, str(copy["rq_kiosk_all"]))
        with tabs:
            columns = st.columns(4)
            for column, (tab_id, icon, label_key) in zip(columns, _TABS):
                with column:
                    if st.button(
                        f":material/{icon}: {copy[label_key]} ({counts[tab_id]})",
                        key=f"rq_tab_{tab_id}",
                        width="stretch",
                        type="primary" if current == tab_id else "secondary",
                    ):
                        st.session_state.rmp_queue_tab = tab_id
                        st.session_state.rmp_queue_page = 1
                        st.rerun()
    st.html(f"<p class='vx-rq-note'>{_esc(copy['rq_demo_note'])}</p>")


def _render_table(copy: dict[str, str | list[str]], rows: list[dict[str, object]]) -> None:
    with st.container(key="rq_head"):
        columns = st.columns(_WIDTHS, vertical_alignment="center")
        for column, label_key in zip(columns, _COLUMNS):
            with column:
                st.html(f"<div class='vx-rq-colhead'>{_esc(copy[label_key])}</div>")
    if not rows:
        st.html(f"<p class='vx-rq-empty'>{_esc(copy['rq_empty'])}</p>")
        return
    page = int(st.session_state.rmp_queue_page)
    start = (page - 1) * _PAGE_SIZE
    for case in rows[start : start + _PAGE_SIZE]:
        _render_row(copy, case)


def _render_row(copy: dict[str, str | list[str]], case: dict[str, object]) -> None:
    case_id = str(case["id"])
    with st.container(key=f"rq_row_{case_id.replace('-', '_')}"):
        columns = st.columns(_WIDTHS, vertical_alignment="center")
        with columns[0]:
            st.html(
                "<div class='vx-rq-id'>"
                f"PATIENT #{_esc(case_id)}</div>"
                "<div class='vx-rq-meta'>"
                f"{_esc(case['name'])} • {_esc(case['demo'])} • "
                f"Kiosk: {_esc(case['kiosk'])}</div>"
            )
        with columns[1]:
            st.html(f"<p class='vx-rq-complaint'>{_esc(case['complaint'])}</p>")
        with columns[2]:
            st.html(_flag_html(case))
        with columns[3]:
            st.html(_vital_html(case))
        with columns[4]:
            st.html(_urgency_html(case))
        with columns[5]:
            st.html(
                "<span class='vx-rq-wait'>"
                "<span class='material-symbols-rounded'>schedule</span>"
                f"{_esc(case['wait_label'])}</span>"
            )
        with columns[6]:
            lines = "".join(f"<span>{_esc(line)}</span>" for line in case["status"])  # type: ignore[union-attr]
            st.html(f"<div class='vx-rq-status'>{lines}</div>")
        with columns[7]:
            action = str(case["action"])
            if st.button(
                str(copy[_ACTION_LABEL[action]]),
                key=f"rq_open_{case_id}",
                width="stretch",
            ):
                st.session_state.rmp_queue_dialog = f"{action}|{case_id}"
                st.rerun()


def _render_footer(copy: dict[str, str | list[str]], rows: list[dict[str, object]]) -> None:
    total = len(rows)
    page = int(st.session_state.rmp_queue_page)
    page_count = max(1, (total + _PAGE_SIZE - 1) // _PAGE_SIZE) if total else 1
    if total:
        start = (page - 1) * _PAGE_SIZE + 1
        end = min(page * _PAGE_SIZE, total)
    else:
        start = 0
        end = 0
    query = str(st.session_state.get("rmp_queue_query") or "")
    kiosk = str(st.session_state.get("rmp_queue_kiosk") or copy["rq_kiosk_all"])
    counts = _counts(query, kiosk, str(copy["rq_kiosk_all"]))
    summary = str(copy["rq_showing"]).format(
        start=start,
        end=end,
        total=total,
        priority=counts["priority"],
        awaiting=counts["awaiting"],
        referred=counts["referred"],
    )
    with st.container(key="rq_footer"):
        info, pager, status = st.columns([1.25, 1, 1.35], vertical_alignment="center")
        with info:
            st.html(f"<p class='vx-rq-showing'>{_esc(summary)}</p>")
        with pager:
            with st.container(horizontal=True, vertical_alignment="center", gap="small", key="rq_pager"):
                if st.button(
                    str(copy["rq_prev"]),
                    key="rq_prev",
                    disabled=page <= 1,
                ):
                    st.session_state.rmp_queue_page = page - 1
                    st.rerun()
                for number in range(1, page_count + 1):
                    if st.button(
                        str(number),
                        key=f"rq_page_{number}",
                        type="primary" if number == page else "secondary",
                    ):
                        st.session_state.rmp_queue_page = number
                        st.rerun()
                if st.button(
                    str(copy["rq_next"]),
                    key="rq_next",
                    disabled=page >= page_count or total == 0,
                ):
                    st.session_state.rmp_queue_page = page + 1
                    st.rerun()
        with status:
            with st.container(horizontal=True, vertical_alignment="center", gap="small"):
                st.html(f"<p class='vx-rq-sys'>{_esc(copy['rq_status'])}</p>")
                if st.button(str(copy["rq_refresh_short"]), key="rq_refresh_foot"):
                    _refresh()
                    st.rerun()


def _maybe_dialog(copy: dict[str, str | list[str]]) -> None:
    token = str(st.session_state.get("rmp_queue_dialog") or "")
    if "|" not in token:
        return
    action, case_id = token.split("|", 1)
    case = _find(case_id)
    if case is None or action not in _ACTION_BODY:
        st.session_state.rmp_queue_dialog = ""
        return
    title = f"{copy[_ACTION_TITLE[action]]} • PATIENT #{case_id}"
    body = str(copy[_ACTION_BODY[action]]).format(name=case["name"], case_id=case_id)

    @st.dialog(title, width="medium", dismissible=False, icon=":material/info:")
    def _dialog() -> None:
        st.write(body)
        if st.button(str(copy["rq_close"]), key="rq_close_dialog"):
            st.session_state.rmp_queue_dialog = ""
            st.rerun()

    _dialog()


def _visible_rows(copy: dict[str, str | list[str]]) -> list[dict[str, object]]:
    tab = str(st.session_state.rmp_queue_tab)
    query = str(st.session_state.get("rmp_queue_query") or "").strip().lower()
    kiosk = str(st.session_state.get("rmp_queue_kiosk") or copy["rq_kiosk_all"])
    rows = [
        case
        for case in _CASES
        if _matches(case, tab, query, kiosk, str(copy["rq_kiosk_all"]))
    ]
    return _ordered(rows)


def _counts(query: str, kiosk: str, all_nodes: str) -> dict[str, int]:
    matched = [
        case
        for case in _CASES
        if _matches(case, "all", query.strip().lower(), kiosk, all_nodes)
    ]
    return {
        "all": len(matched),
        "priority": sum(1 for case in matched if case["group"] == "priority"),
        "awaiting": sum(1 for case in matched if case["group"] == "awaiting"),
        "referred": sum(1 for case in matched if case["group"] == "referred"),
    }


def _matches(
    case: dict[str, object],
    tab: str,
    query: str,
    kiosk: str,
    all_nodes: str,
) -> bool:
    group = str(case["group"])
    if tab == "priority" and group != "priority":
        return False
    if tab == "awaiting" and group != "awaiting":
        return False
    if tab == "referred" and group != "referred":
        return False
    if kiosk and kiosk != all_nodes and str(case["kiosk"]) != kiosk:
        return False
    if not query:
        return True
    return query in _haystack(case)


def _haystack(case: dict[str, object]) -> str:
    flags = " ".join(str(item["text"]) for item in case["flags"])  # type: ignore[index]
    parts = (
        str(case["id"]),
        str(case["name"]),
        str(case["complaint"]),
        str(case["kiosk"]),
        str(case["flag_note"]),
        flags,
    )
    return " ".join(parts).lower()


def _ordered(rows: list[dict[str, object]]) -> list[dict[str, object]]:
    if not st.session_state.rmp_queue_sort_applied:
        return sorted(rows, key=lambda case: int(case["rank"]))
    longest = str(st.session_state.get("rmp_queue_sort") or "") == "Wait Time (Longest)"

    def _key(case: dict[str, object]) -> tuple[int, int]:
        minutes = int(case["wait_minutes"])
        rank = int(case["rank"])
        return (-minutes, rank) if longest else (minutes, rank)

    return sorted(rows, key=_key)


def _clamp_page(total: int) -> None:
    page_count = max(1, (total + _PAGE_SIZE - 1) // _PAGE_SIZE) if total else 1
    page = int(st.session_state.rmp_queue_page or 1)
    if page < 1 or page > page_count:
        st.session_state.rmp_queue_page = min(max(page, 1), page_count)
        st.rerun()


def _flag_html(case: dict[str, object]) -> str:
    lines = _meter_html("flag", case["flags"])  # type: ignore[arg-type]
    note = str(case["flag_note"] or "")
    if note:
        lines += (
            "<span class='vx-rq-check'>"
            "<span class='material-symbols-rounded'>check_circle</span>"
            f"{_esc(note)}</span>"
        )
    return f"<div class='vx-rq-stack'>{lines}</div>"


def _vital_html(case: dict[str, object]) -> str:
    return f"<div class='vx-rq-stack'>{_meter_html('vital', case['vitals'])}</div>"  # type: ignore[arg-type]


def _meter_html(kind: str, items: list[dict[str, str]]) -> str:
    parts: list[str] = []
    for item in items:
        tone = str(item["tone"])
        icon = ""
        if tone == "warn":
            icon = "<span class='material-symbols-rounded'>warning</span>"
        parts.append(
            f"<span class='vx-rq-{kind} is-{_esc(tone)}'>{icon}{_esc(item['text'])}</span>"
        )
    return "".join(parts)


def _urgency_html(case: dict[str, object]) -> str:
    kind = str(case["urgency"])
    icon = _URGENCY_ICON.get(kind, "schedule")
    note = str(case["urgency_note"] or "")
    note_html = f"<span class='vx-rq-badge-note'>{_esc(note)}</span>" if note else ""
    return (
        "<div class='vx-rq-stack'>"
        f"<span class='vx-rq-badge is-{_esc(kind)}'>"
        f"<span class='material-symbols-rounded'>{icon}</span>"
        f"{_esc(case['urgency_label'])}</span>"
        f"{note_html}</div>"
    )


def _find(case_id: str) -> dict[str, object] | None:
    for case in _CASES:
        if case["id"] == case_id:
            return case
    return None


def _reset_page() -> None:
    st.session_state.rmp_queue_page = 1


def _apply_sort() -> None:
    st.session_state.rmp_queue_sort_applied = True
    st.session_state.rmp_queue_page = 1


def _refresh() -> None:
    st.session_state.rmp_queue_refreshed_at = datetime.now(_IST).strftime("%d %b %Y, %H:%M IST")


def _esc(value: object) -> str:
    return html.escape(str(value))
