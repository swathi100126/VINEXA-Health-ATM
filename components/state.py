"""Remember this visit's choices.

Streamlit runs the script again after every click. session_state is the
notebook that keeps language, text size, audio, and the open view.
"""

from __future__ import annotations

import re
from datetime import datetime, timedelta, timezone

import streamlit as st

_IST = timezone(timedelta(hours=5, minutes=30))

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
    "execution_slots": None,
    "closure_clear_requested": False,
    "photo_assessment": "",
    "photo_category": "",
    "blood_path": "",
    "manual_entry": None,
    "fallback_rmp_review": False,
    "fallback_clear_inputs": False,
    "fallback_dialog_open": False,
    "clinician_tab": "queue",
    "clinician_filter": "all",
    "clinician_case": "ATC-2026-1104",
    "clinician_decision": "",
    "clinician_decision_case": "",
    "clinician_referral_record": None,
    "clinician_signoff": None,
    "clinician_audit_extra": None,
    "clinician_dialog": "",
    "admin_tab": "overview",
    "admin_dialog": "",
    "rmp_dialog": "",
    "rmp_show_password": False,
    "rmp_queue_tab": "all",
    "rmp_queue_page": 1,
    "rmp_queue_sort_applied": False,
    "rmp_queue_refreshed_at": "",
    "rmp_queue_dialog": "",
    "rmp_source_playing": False,
    "rmp_source_notes": "",
    "rmp_source_dialog": "",
}


def init_state() -> None:
    """Create each saved value once, the first time the page opens."""
    for key, value in DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = value
    if st.session_state.get("session_cancel_requested") or st.session_state.get(
        "closure_clear_requested"
    ):
        clear_camera_fields()
        clear_intake_fields()
        clear_consent_fields()
        clear_execution_fields()
        clear_fallback_fields()
        st.session_state.session_cancel_requested = False
        st.session_state.closure_clear_requested = False
    if st.session_state.get("fallback_clear_inputs"):
        st.session_state["fallback_rbs"] = ""
        st.session_state["fallback_hb"] = ""
        st.session_state.fallback_clear_inputs = False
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
    """Old temporary stop. Start Guided Tests now opens Screen 06."""
    show_execution()


def show_execution() -> None:
    """Open Screen 06. The first visit loads labelled sample readings."""
    st.session_state.view = "execution"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    if st.session_state.get("execution_slots") is None:
        fill_demo_execution()


def show_screen_seven_placeholder() -> None:
    """Old temporary stop. Proceed now opens Screen 07."""
    show_summary()


def show_summary() -> None:
    """Open Screen 07. Samples, the transcript, and the photo stay as they are."""
    st.session_state.view = "summary"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_closure() -> None:
    """Open Screen 08 and clear this visit's memory on the next run."""
    st.session_state.view = "closure"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False
    st.session_state.closure_clear_requested = True


def fill_demo_execution() -> None:
    """Load the three page-6 samples. They are not device readings."""
    st.session_state.execution_slots = _demo_slots()


def repeat_execution() -> None:
    """Clear the samples so each slot is Pending and not validated."""
    st.session_state.execution_slots = _pending_slots()


def apply_next_demo_sample() -> None:
    """Fill the first Pending slot with its labelled sample."""
    slots = dict(st.session_state.get("execution_slots") or _pending_slots())
    samples = _demo_slots()
    for key in ("bp", "spo2", "temp"):
        slot = slots.get(key) or {}
        if slot.get("status") != "demo":
            slots[key] = samples[key]
            break
    st.session_state.execution_slots = slots


def execution_ready() -> bool:
    """True only when blood pressure, oxygen, and temperature samples are filled."""
    slots = st.session_state.get("execution_slots") or {}
    for key in ("bp", "spo2", "temp"):
        slot = slots.get(key) or {}
        if slot.get("status") != "demo":
            return False
        if not str(slot.get("value") or "").strip():
            return False
        if not str(slot.get("unit") or "").strip():
            return False
        if not str(slot.get("device_id") or "").strip():
            return False
    return True


def show_fallback() -> None:
    """Open Screen 09. The camera and microphone stay off."""
    st.session_state.view = "fallback"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_clinician() -> None:
    """Open Screen 10. The camera and microphone stay off."""
    st.session_state.view = "clinician"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_admin() -> None:
    """Open Screen 11. The camera and microphone stay off."""
    st.session_state.view = "admin"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_rmp_login() -> None:
    """Open Screen 12. The camera and microphone stay off."""
    st.session_state.view = "rmp"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_rmp_queue() -> None:
    """Open Screen 13. The camera and microphone stay off."""
    st.session_state.view = "rmp_queue"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def show_rmp_source() -> None:
    """Open Screen 14. The camera and microphone stay off."""
    st.session_state.view = "rmp_source"
    st.session_state.camera_enabled = False
    st.session_state.mic_enabled = False


def save_clinician_referral(case_id: str, destination: str) -> None:
    """Remember a demonstration referral. Nothing is sent."""
    record = {
        "case_id": case_id,
        "destination": destination,
        "clinician": "Dr. Vinod Kumar Pentakota, RMP",
        "entered_at": _ist_clock(),
        "sent": False,
    }
    st.session_state.clinician_referral_record = record
    _append_clinician_audit(
        f"{record['entered_at']} • Demonstration referral recorded for "
        f"{case_id}: {destination}. Not sent."
    )


def save_clinician_signoff(case_id: str, decision: str, notes: str, confirmed: bool) -> str:
    """Store a demonstration sign-off. A report is never issued."""
    if not confirmed:
        return "An authorized RMP must confirm this review. No report was signed or issued."
    if not str(decision or "").strip():
        return "Choose a clinician decision first. No report was signed or issued."
    record = {
        "label": "DEMONSTRATION SIGN-OFF",
        "issued": False,
        "case_id": case_id,
        "decision": decision,
        "notes": notes,
        "clinician": "Dr. Vinod Kumar Pentakota, RMP",
        "entered_at": _ist_clock(),
        "message": "No report was signed or issued. No authenticated RMP account is connected.",
    }
    st.session_state.clinician_signoff = record
    _append_clinician_audit(
        f"{record['entered_at']} • DEMONSTRATION SIGN-OFF recorded for {case_id}. "
        "No report was signed or issued."
    )
    return ""


def _append_clinician_audit(line: str) -> None:
    extra = list(st.session_state.get("clinician_audit_extra") or [])
    extra.append(line)
    st.session_state.clinician_audit_extra = extra


def defer_photo_assessment() -> None:
    """Mark the rash photo deferred. No condition is assigned."""
    st.session_state.photo_assessment = "deferred"
    st.session_state.photo_category = "not_assessed"
    st.session_state.rash_photo_confirmed = False
    st.session_state.fallback_rmp_review = True


def defer_blood_tests() -> None:
    """Skip the offline blood tests. No RBS or Hb value is stored."""
    st.session_state.blood_path = "deferred"
    st.session_state.manual_entry = None
    st.session_state.fallback_rmp_review = True
    st.session_state.fallback_clear_inputs = True


def save_manual_entry(rbs_raw: str, hb_raw: str, staff_id: str, attested: bool) -> str:
    """Store an operator reading labelled MANUAL ENTRY. Returns an error, or ""."""
    record, error = validate_manual_entry(rbs_raw, hb_raw, staff_id, attested)
    if error or record is None:
        return error or "No result was saved."
    record["entered_at"] = _ist_clock()
    st.session_state.manual_entry = record
    st.session_state.blood_path = "manual"
    st.session_state.fallback_rmp_review = True
    return ""


def fallback_ready() -> bool:
    """True when the photo is deferred and blood tests are deferred or manual."""
    photo_ok = (
        st.session_state.get("photo_assessment") == "deferred"
        and st.session_state.get("photo_category") == "not_assessed"
    )
    blood = st.session_state.get("blood_path")
    if blood == "deferred":
        blood_ok = st.session_state.get("manual_entry") is None
    elif blood == "manual":
        blood_ok = _manual_record_ready(st.session_state.get("manual_entry"))
    else:
        blood_ok = False
    return photo_ok and blood_ok


def fallback_block_reason() -> str:
    """Say which fallback choice is still missing. Empty when the path is ready."""
    if fallback_ready():
        return ""
    missing: list[str] = []
    if st.session_state.get("photo_assessment") != "deferred":
        missing.append("continue without a photo category")
    blood = st.session_state.get("blood_path")
    if blood == "manual" and not _manual_record_ready(st.session_state.get("manual_entry")):
        missing.append("save the authorized manual results")
    elif blood not in {"deferred", "manual"}:
        missing.append("defer the blood tests or save authorized manual results")
    if not missing:
        return "Choose a complete fallback path before continuing."
    return "Before continuing, " + " and ".join(missing) + "."


def proceed_to_clinician() -> bool:
    """Open Screen 10 only for a complete fallback path. Those choices stay."""
    if not fallback_ready():
        return False
    show_clinician()
    return True


def retake_from_fallback() -> None:
    """Return to Screen 04. The new picture is not treated as acceptable."""
    st.session_state.photo_assessment = ""
    st.session_state.photo_category = ""
    st.session_state.rash_photo_confirmed = False
    st.session_state.rash_retake_requested = True
    show_camera()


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


def clear_execution_fields() -> None:
    """Drop the demonstration vitals. The next Screen 06 visit can load them again."""
    st.session_state.execution_slots = None


def clear_fallback_fields() -> None:
    """Drop Screen 09 choices so the next visit does not inherit them."""
    st.session_state.photo_assessment = ""
    st.session_state.photo_category = ""
    st.session_state.blood_path = ""
    st.session_state.manual_entry = None
    st.session_state.fallback_rmp_review = False
    st.session_state.fallback_clear_inputs = False
    st.session_state.fallback_dialog_open = False
    for key in (
        "fallback_rbs",
        "fallback_hb",
        "fallback_staff_id",
        "fallback_attest",
        "fallback_language",
    ):
        st.session_state.pop(key, None)


def validate_manual_entry(
    rbs_raw: str,
    hb_raw: str,
    staff_id: str,
    attested: bool,
) -> tuple[dict[str, object] | None, str]:
    """Check an operator reading. A failure returns no record and saves nothing."""
    if not attested:
        return None, "An authorized operator must confirm this entry. No result was saved."
    staff = " ".join(str(staff_id).split())
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{3,31}", staff):
        return None, (
            "Enter a staff ID of 4 to 32 letters, numbers, or hyphens. "
            "No result was saved."
        )
    rbs, rbs_error = _parse_reading(rbs_raw, 20, 800, "Random Blood Sugar")
    if rbs_error:
        return None, rbs_error
    hb, hb_error = _parse_reading(hb_raw, 1, 25, "Hemoglobin")
    if hb_error:
        return None, hb_error
    return {
        "rbs_value": rbs,
        "rbs_unit": "mg/dL",
        "hb_value": hb,
        "hb_unit": "g/dL",
        "label": "MANUAL ENTRY",
        "operator_id": staff,
        "source": "standalone cartridge reading",
        "device_output": False,
        "requires_rmp_review": True,
    }, ""


def _parse_reading(raw: str, low: float, high: float, name: str) -> tuple[str, str]:
    text = str(raw).strip().replace(",", "")
    if not text:
        return "", f"Enter {name}. No result was saved."
    try:
        value = float(text)
    except ValueError:
        return "", f"{name} must be a number. No result was saved."
    if value != value or value in {float("inf"), float("-inf")}:
        return "", f"{name} must be a number. No result was saved."
    if value < low or value > high:
        return "", (
            f"{name} must be between {low:g} and {high:g}. No result was saved."
        )
    return _format_number(value), ""


def _format_number(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


def _manual_record_ready(record: object) -> bool:
    if not isinstance(record, dict):
        return False
    return bool(
        record.get("label") == "MANUAL ENTRY"
        and record.get("device_output") is False
        and record.get("requires_rmp_review")
        and str(record.get("operator_id") or "").strip()
        and str(record.get("rbs_value") or "").strip()
        and str(record.get("hb_value") or "").strip()
        and str(record.get("entered_at") or "").strip()
        and str(record.get("source") or "").strip()
    )


def _ist_clock() -> str:
    return datetime.now(_IST).strftime("%d %b %Y • %H:%M IST")


def _pending_slots() -> dict[str, dict[str, str]]:
    blank = {"value": "", "unit": "", "detail": "", "device_id": "", "status": "pending"}
    return {"bp": dict(blank), "spo2": dict(blank), "temp": dict(blank)}


def _demo_slots() -> dict[str, dict[str, str]]:
    """Fixed page-6 samples. Value and unit are stored apart."""
    return {
        "bp": {
            "value": "120 / 80",
            "unit": "mmHg",
            "detail": "Pulse: 72 bpm",
            "device_id": "ATC-BP-201 • Omron Professional",
            "status": "demo",
        },
        "spo2": {
            "value": "98",
            "unit": "%",
            "detail": "Pulse: 73 bpm • Perf: 4.2%",
            "device_id": "ATC-SPO2-302 • Nellcor Optical Sensor",
            "status": "demo",
        },
        "temp": {
            "value": "98.4",
            "unit": "°F",
            "detail": "36.9°C • Forehead Scan",
            "device_id": "ATC-IR-505 • Heitronics Precision IR",
            "status": "demo",
        },
    }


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
