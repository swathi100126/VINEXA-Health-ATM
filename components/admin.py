"""Screen 11: administration, operations, and audit dashboard.

Every figure, device status, and audit row is demonstration content.
Nothing here reads a monitor, a device, or a backup service.
"""

from __future__ import annotations

import html
from pathlib import Path

import streamlit as st

from components.copy import ADMIN_KEY_CAPABILITIES
from components.state import show_rmp_login

LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "logo_mark.png"

_TABS = (
    ("overview", "ad_tab_overview"),
    ("devices", "ad_tab_devices"),
    ("audit", "ad_tab_audit"),
    ("latency", "ad_tab_latency"),
    ("backup", "ad_tab_backup"),
    ("config", "ad_tab_config"),
)

_SPARK = (62, 70, 66, 78, 74, 84, 80, 92)

_KPIS = (
    {
        "value": "99.94%",
        "label": "30-Day Network Uptime",
        "lines": ("Connected Kiosks: 12 / 12 Active",),
        "spark": True,
    },
    {
        "value": "142 ms",
        "label": "P95 API Response Time",
        "lines": ("Speech: 185 ms", "Rule Engine: 24 ms", "Device Ingestion: 48 ms"),
        "spark": False,
    },
    {
        "value": "3,482",
        "label": "Dec 2026 to Date",
        "lines": ("100% Traceable", "Zero Failed Session Resets"),
        "spark": False,
    },
    {
        "value": "100% VERIFIED",
        "label": "Last Snapshot: 21:00 IST (Daily Differential)",
        "lines": ("Restore Drill Passed (14 mins recovery)",),
        "spark": False,
    },
)

_DEVICES = (
    ("science", "Hemoglobin (Hb)", "POC Analyzer", "ATC-POC-HYD-401", "01 Dec 2026, 21:18 IST"),
    ("water_drop", "Lipid Profile", "POC Analyzer", "ATC-POC-HYD-402", "01 Dec 2026, 21:12 IST"),
    ("biotech", "HbA1c", "POC Analyzer", "ATC-POC-HYD-403", "01 Dec 2026, 21:06 IST"),
    ("monitor_heart", "Random Blood Sugar (RBS)", "Analyzer", "ATC-POC-HYD-404", "01 Dec 2026, 20:58 IST"),
    ("speed", "Blood Pressure (NIBP)", "Sphygmomanometer", "ATC-NIBP-HYD-405", "01 Dec 2026, 20:51 IST"),
    ("favorite", "Pulse Oximeter (SpO2)", "Pulse oximeter", "ATC-SPO2-HYD-406", "01 Dec 2026, 20:46 IST"),
    ("photo_camera", "Kiosk Camera", "Rash Visual Assessment", "Kiosk-Cam-02", "01 Dec 2026, 21:24 IST"),
)

_LATENCY = (
    ("Speech Recognition (STT)", "185 ms", "SLA < 400 ms", 46),
    ("Clinical Rules & Safety Triage", "24 ms", "SLA < 50 ms", 48),
    ("Image Assessment Model (Rash)", "680 ms", "SLA < 800 ms", 85),
    ("Device Data Ingestion & Validation", "48 ms", "SLA < 100 ms", 48),
    ("Report Generation (PDF/Synthesis)", "112 ms", "SLA < 300 ms", 37),
)

_AUDIT = (
    (
        "01 Dec 2026, 21:40 IST",
        "System",
        "AUD-DEMO-11041",
        "Session Completed – All Local Kiosk Data Securely Wiped.",
        "10.8.14.21 / VIN-78401-POC",
        "DEMO-7F3A",
    ),
    (
        "01 Dec 2026, 21:36 IST",
        "RMP",
        "AUD-DEMO-11040",
        "Approved & Signed Patient Case Report.",
        "10.8.14.8 / RMP-DEMO",
        "DEMO-91C2",
    ),
    (
        "01 Dec 2026, 21:24 IST",
        "ATC-POC-HYD-401",
        "AUD-DEMO-11039",
        "Device Ingestion: Hemoglobin Reading.",
        "10.8.14.21 / VIN-78401-POC",
        "DEMO-44BE",
    ),
    (
        "01 Dec 2026, 21:22 IST",
        "System",
        "AUD-DEMO-11038",
        "Deterministic Safety Triage Executed.",
        "10.8.14.21 / VIN-78401-POC",
        "DEMO-C08D",
    ),
    (
        "01 Dec 2026, 21:20 IST",
        "Kiosk-Cam-02",
        "AUD-DEMO-11037",
        "Confirmed Visual Capture.",
        "10.8.14.21 / VIN-78401-POC",
        "DEMO-15AA",
    ),
    (
        "01 Dec 2026, 21:16 IST",
        "Patient (ATC-1104)",
        "AUD-DEMO-11036",
        "DPDP Act 2023 Compliant Consent Captured & Logged.",
        "10.8.14.21 / VIN-78401-POC",
        "DEMO-E2F0",
    ),
)


def render_admin(copy: dict[str, str | list[str]]) -> None:
    """Draw the Screen 11 dashboard. The camera stays off."""
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    _render_header(copy)
    _render_tabs(copy)
    if str(st.session_state.admin_tab) != "overview":
        st.info(str(copy["ad_placeholder"]))
    else:
        _render_kpis(copy)
        left, right = st.columns([1.15, 1], gap="medium")
        with left:
            _render_devices(copy)
        with right:
            _render_performance(copy)
        _render_audit(copy)
        _render_footer(copy)
    _render_continue(copy)
    _maybe_dialog(copy)


def render_admin_key_capabilities() -> None:
    """English capability line at the bottom of the Screen 11 border."""
    st.html(f"<p class='vx-keycaps'>{_esc(ADMIN_KEY_CAPABILITIES)}</p>")


def _render_continue(copy: dict[str, str | list[str]]) -> None:
    """Open Screen 12. The admin dashboard stays on this session."""
    if st.button(str(copy["ad_next"]), key="ad_next", width="stretch"):
        show_rmp_login()
        st.rerun()
    st.html(f"<p class='vx-ad-note'>{_esc(copy['ad_next_note'])}</p>")


def _render_header(copy: dict[str, str | list[str]]) -> None:
    with st.container(key="ad_header"):
        brand, person = st.columns([1.35, 1], vertical_alignment="center")
        with brand:
            mark, name = st.columns([0.16, 0.84], vertical_alignment="center")
            with mark:
                st.image(str(LOGO_PATH), width=48, alt="VINEXA")
            with name:
                st.html(
                    "<div class='vx-ad-name'>VINEXA<span class='vx-tm'>™</span></div>"
                    f"<div class='vx-ad-tag'>{_esc(copy['ad_title'])}</div>"
                    f"<div class='vx-ad-tag'>{_esc(copy['ad_network'])}</div>"
                )
        with person:
            st.html(
                "<div class='vx-ad-person'>"
                f"<span class='vx-ad-pill'>{_esc(copy['ad_status'])}</span>"
                f"<span class='vx-ad-demo'>{_esc(copy['ad_demo_status'])}</span>"
                f"<b>{_esc(copy['ad_user'])}</b>"
                f"<span>{_esc(copy['ad_role'])}</span>"
                f"<span>{_esc(copy['ad_site'])}</span>"
                f"<span>{_esc(copy['ad_account'])}</span>"
                "</div>"
            )


def _render_tabs(copy: dict[str, str | list[str]]) -> None:
    current = str(st.session_state.admin_tab)
    with st.container(key="ad_tabbar"):
        columns = st.columns(6)
        for column, (tab_id, label_key) in zip(columns, _TABS):
            with column:
                if st.button(
                    str(copy[label_key]),
                    key=f"ad_tab_{tab_id}",
                    width="stretch",
                    type="primary" if current == tab_id else "secondary",
                ):
                    st.session_state.admin_tab = tab_id
                    st.rerun()


def _render_kpis(copy: dict[str, str | list[str]]) -> None:
    columns = st.columns(4, gap="small")
    for index, (column, card) in enumerate(zip(columns, _KPIS)):
        with column:
            with st.container(key=f"ad_kpi_{index}"):
                lines = "".join(f"<span>{_esc(line)}</span>" for line in card["lines"])
                spark = _sparkline() if card["spark"] else ""
                st.html(
                    "<article class='vx-ad-kpi'>"
                    f"<b>{_esc(card['value'])}</b>"
                    f"<em>{_esc(copy['ad_demo_data'])}</em>"
                    f"<strong>{_esc(card['label'])}</strong>"
                    f"{lines}{spark}"
                    "</article>"
                )


def _sparkline() -> str:
    bars = "".join(f"<i style='height:{height}%'></i>" for height in _SPARK)
    return f"<span class='vx-ad-spark' aria-hidden='true'>{bars}</span>"


def _render_devices(copy: dict[str, str | list[str]]) -> None:
    st.html(
        f"<h2 class='vx-ad-section'>{_esc(copy['ad_devices_title'])}</h2>"
        f"<p class='vx-ad-note'>{_esc(copy['ad_devices_note'])}</p>"
    )
    for start in range(0, len(_DEVICES), 2):
        columns = st.columns(2, gap="small")
        for column, device in zip(columns, _DEVICES[start : start + 2]):
            icon, name, kind, device_id, tested = device
            with column:
                with st.container(key=f"ad_dev_{device_id.lower().replace('-', '_')}"):
                    mark, body = st.columns([0.22, 0.78], vertical_alignment="center")
                    with mark:
                        st.markdown(f":material/{icon}:")
                    with body:
                        st.html(
                            "<article class='vx-ad-device'>"
                            f"<b>{_esc(name)}</b>"
                            f"<span>{_esc(kind)}</span>"
                            f"<span class='vx-ad-ready'>{_esc(copy['ad_ready'])}</span>"
                            f"<span>{_esc(device_id)}</span>"
                            f"<span>Last test: {_esc(tested)}</span>"
                            f"<em>{_esc(copy['ad_demo_status'])}</em>"
                            "</article>"
                        )


def _render_performance(copy: dict[str, str | list[str]]) -> None:
    rows = "".join(
        "<li>"
        f"<span><b>{_esc(name)}</b> {_esc(value)} | {_esc(sla)}</span>"
        f"<i style='width:{width}%'></i>"
        "</li>"
        for name, value, sla, width in _LATENCY
    )
    backup = "".join(
        f"<span>{_esc(copy[key])}</span>"
        for key in (
            "ad_backup_where",
            "ad_backup_last",
            "ad_backup_integrity",
            "ad_backup_drill",
            "ad_backup_time",
            "ad_backup_hash",
            "ad_backup_note",
        )
    )
    st.html(
        f"<h2 class='vx-ad-section'>{_esc(copy['ad_perf_title'])}</h2>"
        "<section class='vx-ad-card'>"
        f"<h3>{_esc(copy['ad_latency_title'])}</h3>"
        f"<p>{_esc(copy['ad_latency_note'])}</p>"
        f"<ul class='vx-ad-bars'>{rows}</ul>"
        "</section>"
        "<section class='vx-ad-card'>"
        f"<h3>{_esc(copy['ad_backup_title'])}</h3>"
        f"<div class='vx-ad-backup'>{backup}</div>"
        "</section>"
    )


def _render_audit(copy: dict[str, str | list[str]]) -> None:
    headers = (
        "ad_col_time",
        "ad_col_actor",
        "ad_col_event",
        "ad_col_desc",
        "ad_col_ip",
        "ad_col_hash",
    )
    head = "".join(f"<th>{_esc(copy[key])}</th>" for key in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{_esc(cell)}</td>" for cell in row) + "</tr>"
        for row in _AUDIT
    )
    st.html(
        "<section class='vx-ad-audit'>"
        f"<h2 class='vx-ad-section'>{_esc(copy['ad_audit_title'])}</h2>"
        f"<p>{_esc(copy['ad_audit_note'])}</p>"
        "<table>"
        f"<thead><tr>{head}</tr></thead>"
        f"<tbody>{body}</tbody>"
        "</table>"
        "</section>"
    )


def _render_footer(copy: dict[str, str | list[str]]) -> None:
    lines = "".join(
        f"<span>{_esc(copy[key])}</span>"
        for key in (
            "ad_version",
            "ad_compliance",
            "ad_dpdp",
            "ad_health",
            "ad_errors",
            "ad_refresh",
        )
    )
    st.html(f"<footer class='vx-ad-foot'>{lines}</footer>")
    export_col, drill_col = st.columns(2)
    with export_col:
        if st.button(str(copy["ad_export"]), key="ad_export", width="stretch"):
            st.session_state.admin_dialog = "export"
            st.rerun()
    with drill_col:
        if st.button(str(copy["ad_drill"]), key="ad_drill", width="stretch"):
            st.session_state.admin_dialog = "drill"
            st.rerun()


def _maybe_dialog(copy: dict[str, str | list[str]]) -> None:
    kind = str(st.session_state.get("admin_dialog") or "")
    if kind == "export":
        _open_notice(str(copy["ad_export_title"]), str(copy["ad_export_body"]), copy, "ad_close_export")
    elif kind == "drill":
        _open_notice(str(copy["ad_drill_title"]), str(copy["ad_drill_body"]), copy, "ad_close_drill")


def _open_notice(title: str, body: str, copy: dict[str, str | list[str]], close_key: str) -> None:
    @st.dialog(title, width="medium", dismissible=False, icon=":material/info:")
    def _dialog() -> None:
        st.write(body)
        if st.button(str(copy["ad_close"]), key=close_key):
            st.session_state.admin_dialog = ""
            st.rerun()

    _dialog()


def _esc(value: object) -> str:
    return html.escape(str(value))
