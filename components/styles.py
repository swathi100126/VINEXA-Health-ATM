"""Kiosk colours and text-size steps.

The theme file sets the base look. This CSS matches the welcome screen
more closely: pill buttons, the gradient start button, and five sizes.
"""

from __future__ import annotations

import streamlit as st

# Whole-page scale. Index 2 is normal, matching the design.
ZOOM_BY_STEP = {
    0: 0.9,
    1: 0.95,
    2: 1.0,
    3: 1.1,
    4: 1.22,
}


def inject_styles(font_step: int, language: str) -> None:
    """Apply the kiosk CSS for this visit's text size and language."""
    zoom = ZOOM_BY_STEP.get(int(font_step), 1.0)
    selected = language if language in {"en", "te", "hi", "ta", "kn"} else "en"
    st.html(
        f"""
        <style>
        header[data-testid="stHeader"] {{
            height: 0;
            background: transparent;
        }}
        div[data-testid="stToolbar"] {{
            display: none;
        }}
        footer {{
            display: none;
        }}
        .block-container {{
            max-width: 1180px;
            padding-top: 0.8rem;
            padding-bottom: 0.4rem;
            zoom: {zoom};
        }}
        div[data-testid="stDialog"] {{
            zoom: {zoom};
        }}
        .vx-spec-kicker {{
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 700;
            letter-spacing: 0.06em;
            margin: 0;
        }}
        .vx-spec-title {{
            color: #10233F;
            font-size: 1.55rem;
            font-weight: 800;
            line-height: 1.2;
            margin: 0.22rem 0 0.45rem;
        }}
        .vx-spec-right {{
            text-align: right;
        }}
        .vx-spec-badge {{
            display: inline-block;
            background: #D7ECFB;
            color: #145A94;
            border-radius: 999px;
            padding: 0.22rem 0.7rem;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.03em;
        }}
        .vx-spec-name {{
            color: #10233F;
            font-size: 0.98rem;
            font-weight: 700;
            margin-top: 0.35rem;
        }}
        .vx-spec-line {{
            height: 2px;
            width: 100%;
            background: #10233F;
            margin: 0.1rem 0 0.85rem;
            border-radius: 1px;
        }}
        .st-key-kiosk_shell {{
            border: 2px solid #8AA4B8 !important;
            border-radius: 16px !important;
            padding: 1rem 1.15rem 0.85rem !important;
            background: #ffffff;
            box-shadow: 0 8px 24px rgba(16, 42, 67, 0.08);
        }}
        .vx-name {{
            color: #10233F;
            font-size: 1.85rem;
            font-weight: 800;
            letter-spacing: 0.06em;
            line-height: 1;
            margin: 0;
        }}
        .vx-tm {{
            font-size: 0.45em;
            vertical-align: super;
            letter-spacing: 0;
        }}
        .vx-tag, .vx-site {{
            color: #8AA0B4;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.04em;
            line-height: 1.35;
            margin-top: 0.28rem;
        }}
        .vx-site {{
            text-align: right;
            margin: 0 0 0.35rem;
        }}
        .st-key-kiosk_header {{
            border-bottom: 1px solid #E6EEF5;
            padding-bottom: 0.35rem;
            margin-bottom: 0.85rem;
        }}
        .st-key-font_down button,
        .st-key-font_up button {{
            width: 42px;
            min-height: 42px;
            padding: 0;
            border-radius: 10px !important;
            background: #ffffff;
            border: 1px solid #D5E3EE !important;
            color: #10233F !important;
            font-weight: 700;
        }}
        .st-key-audio_toggle button,
        .st-key-operator_help button {{
            border-radius: 999px !important;
            background: #ffffff;
            border: 1px solid #D5E3EE !important;
            color: #10233F !important;
            font-weight: 600;
            min-height: 42px;
        }}
        .vx-kicker, .vx-lang-label {{
            color: #7B93A8;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.11em;
            margin: 0;
        }}
        .vx-title {{
            color: #10233F;
            font-size: 2.05rem;
            font-weight: 800;
            line-height: 1.15;
            margin: 0.3rem 0 0.35rem;
        }}
        .vx-lead {{
            color: #1A3148;
            font-weight: 700;
            margin: 0.15rem 0;
        }}
        .vx-points, .vx-time {{
            color: #5E7388;
            margin: 0.15rem 0 0.2rem;
        }}
        .vx-rule {{
            border: 0;
            border-top: 1px solid #E6EEF5;
            margin: 0.85rem 0 0.15rem;
        }}
        .vx-lang-label {{
            margin: 0.75rem 0 0.15rem;
        }}
        .st-key-start_card {{
            background: #ffffff;
            border: 1px solid #E7EEF5 !important;
            border-radius: 24px !important;
            box-shadow: 0 10px 28px rgba(16, 42, 67, 0.06);
            padding: 0.4rem 0.2rem 0.2rem;
        }}
        div[class*="st-key-lang_"] button {{
            border-radius: 999px !important;
            background: #ffffff;
            border: 1px solid #E2E8F0 !important;
            color: #10233F !important;
            font-weight: 600;
            min-height: 46px;
        }}
        .st-key-lang_{selected} button {{
            background: #E7F3FF !important;
            border: 1.5px solid #3B82F6 !important;
            color: #10233F !important;
        }}
        .st-key-start_checkup button {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 58px;
            font-weight: 800;
            letter-spacing: 0.06em;
            box-shadow: 0 8px 18px rgba(30, 160, 200, 0.28);
        }}
        .vx-doctor {{
            position: relative;
            line-height: 0;
        }}
        .vx-doctor img {{
            width: 100%;
            height: auto;
            display: block;
            border-radius: 28px;
        }}
        .vx-bubble {{
            position: absolute;
            left: 57%;
            top: 5%;
            width: 39%;
            box-sizing: border-box;
            display: flex;
            align-items: center;
            color: #10233F;
            background: #ffffff;
            border-radius: 18px;
            padding: 0.65rem 0.7rem;
            font-weight: 700;
            line-height: 1.3;
            font-size: 0.92rem;
            text-align: left;
            white-space: pre-line;
            box-shadow: 0 8px 18px rgba(16, 42, 67, 0.08);
        }}
        .vx-foot {{
            display: flex;
            gap: 0.55rem;
            align-items: flex-start;
            color: #5E7388;
            font-size: 0.78rem;
            line-height: 1.35;
        }}
        .vx-foot strong {{
            color: #10233F;
        }}
        .vx-icon {{
            width: 22px;
            height: 22px;
            flex: 0 0 22px;
            margin-top: 0.1rem;
        }}
        .st-key-footer_bar {{
            border-top: 1px solid #E6EEF5;
            margin-top: 0.6rem;
            padding-top: 0.7rem;
        }}
        .st-key-emergency_assistance button {{
            background: #ffffff !important;
            color: #E11D48 !important;
            border: 1.5px solid #FB7185 !important;
            border-radius: 12px !important;
            font-weight: 700;
            min-height: 46px;
        }}
        .vx-placeholder {{
            background: #ffffff;
            border: 1px solid #E7EEF5;
            border-radius: 24px;
            box-shadow: 0 10px 28px rgba(16, 42, 67, 0.06);
            padding: 2rem 1.5rem;
            margin: 1.2rem 0 1rem;
        }}
        .vx-placeholder h2 {{
            color: #10233F;
            margin: 0 0 0.4rem;
        }}
        .vx-placeholder p {{
            color: #5E7388;
            margin: 0;
        }}
        .vx-steps {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.45rem 0.8rem;
            list-style: none;
            margin: 0 0 0.9rem;
            padding: 0;
        }}
        .vx-step {{
            display: flex;
            align-items: center;
            gap: 0.35rem;
            color: #8AA0B4;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        .vx-step span {{
            width: 1.35rem;
            height: 1.35rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border: 1px solid #D5E3EE;
            background: #ffffff;
        }}
        .vx-step.is-current {{
            color: #145A94;
        }}
        .vx-step.is-current span,
        .vx-step.is-done span {{
            background: #1B8FD0;
            border-color: #1B8FD0;
            color: #ffffff;
        }}
        .vx-consent-title {{
            color: #10233F;
            font-size: 1.25rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0.2rem 0 0.25rem;
        }}
        .vx-consent-intro,
        .vx-consent-notice,
        .vx-keycaps {{
            color: #5E7388;
            margin: 0.15rem 0 0.75rem;
        }}
        .vx-consent-card {{
            background: #F3F9FD;
            border: 1px solid #D5E6F2;
            border-radius: 16px;
            padding: 0.9rem 1rem 0.4rem;
            margin-bottom: 0.8rem;
        }}
        .vx-consent-card-title,
        .vx-consent-auth {{
            color: #10233F;
            font-size: 1.02rem;
            font-weight: 800;
            margin: 0 0 0.25rem;
        }}
        .vx-consent-sub {{
            color: #1A3148;
            font-weight: 700;
            margin: 0 0 0.35rem;
        }}
        .vx-consent-list {{
            margin: 0.2rem 0 0.6rem;
            padding-left: 1.15rem;
            color: #1A3148;
        }}
        .vx-consent-list li {{
            margin: 0.28rem 0;
        }}
        .st-key-consent_continue button {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-consent_back button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 700;
        }}
        .vx-keycaps {{
            border-top: 1px solid #E6EEF5;
            padding-top: 0.7rem;
            font-size: 0.82rem;
        }}
        .vx-intake-meta {{
            display: flex;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 0.45rem 0.7rem;
            color: #5E7388;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .vx-intake-steps {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.35rem 0.45rem;
            list-style: none;
            margin: 0.35rem 0 0.9rem;
            padding: 0.55rem 0 0.7rem;
            border-bottom: 1px solid #E6EEF5;
        }}
        .vx-intake-steps i {{
            color: #B7C9D6;
            font-style: normal;
        }}
        .vx-intake-step {{
            color: #8AA0B4;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .vx-intake-step.is-current {{
            color: #145A94;
        }}
        .vx-intake-step.is-done {{
            color: #1A3148;
        }}
        .st-key-intake_voice,
        .st-key-intake_summary {{
            border: 1px solid #D5E6F2 !important;
            border-radius: 16px !important;
            padding: 0.85rem 0.95rem 0.7rem !important;
            background: #ffffff;
        }}
        .vx-intake-title {{
            color: #10233F;
            font-size: 1.05rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.25rem;
        }}
        .vx-intake-intro,
        .vx-demo-note,
        .vx-demo-caption,
        .vx-summary-wait,
        .vx-add-note {{
            color: #5E7388;
            font-size: 0.86rem;
            margin: 0 0 0.55rem;
        }}
        .vx-mic-card {{
            background: #F4FBFD;
            border: 1px solid #D7EEF5;
            border-radius: 16px;
            text-align: center;
            padding: 0.85rem 0.7rem 0.55rem;
            margin-bottom: 0.55rem;
        }}
        .vx-mic-badge {{
            display: inline-block;
            background: #E7F6F8;
            color: #147E9A;
            border-radius: 999px;
            padding: 0.22rem 0.7rem;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.04em;
        }}
        .vx-mic-card.is-standby .vx-mic-badge {{
            background: #F4F7FA;
            color: #5E7388;
        }}
        .vx-mic-row {{
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.65rem;
            margin: 0.75rem 0 0.35rem;
        }}
        .vx-mic-circle {{
            width: 86px;
            height: 86px;
            border-radius: 999px;
            display: flex;
            align-items: center;
            justify-content: center;
            background: radial-gradient(circle at 40% 35%, #5FE0E8, #1B8FD0 72%);
            box-shadow: 0 8px 18px rgba(27, 143, 208, 0.25);
        }}
        .vx-mic-circle svg {{
            width: 34px;
            height: 34px;
        }}
        .vx-wave {{
            display: flex;
            align-items: center;
            gap: 3px;
            height: 42px;
        }}
        .vx-wave span {{
            width: 4px;
            height: 18px;
            border-radius: 4px;
            background: #8FD8E4;
            transform: scaleY(0.45);
        }}
        .vx-mic-card.is-active .vx-wave span {{
            animation: vx-eq 0.9s ease-in-out infinite;
            background: #1ECAD3;
        }}
        @keyframes vx-eq {{
            0%, 100% {{ transform: scaleY(0.35); }}
            50% {{ transform: scaleY(1); }}
        }}
        .vx-mic-status {{
            color: #147E9A;
            font-size: 0.82rem;
            font-weight: 700;
            margin: 0.2rem 0;
        }}
        .vx-quote,
        .vx-original {{
            color: #1A3148;
            font-size: 0.88rem;
            margin: 0.35rem 0 0.55rem;
        }}
        .vx-transcript-label {{
            color: #8AA0B4;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            margin-bottom: 0.25rem;
        }}
        .vx-edited-note,
        .vx-summary-edited,
        .vx-edit-hint {{
            color: #8A5A12;
            background: #FFF8EC;
            border-radius: 10px;
            padding: 0.4rem 0.6rem;
            font-size: 0.82rem;
            margin: 0.35rem 0;
        }}
        .vx-group {{
            color: #10233F;
            font-size: 0.92rem;
            font-weight: 800;
            margin: 0.55rem 0 0.3rem;
        }}
        .vx-pills {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem;
        }}
        .vx-pill {{
            border-radius: 999px;
            padding: 0.22rem 0.62rem;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .vx-pill em {{
            font-style: normal;
            font-weight: 800;
        }}
        .vx-pill.is-confirmed {{
            background: #E7F4FC;
            color: #145A94;
            border: 1px solid #B7D9F2;
        }}
        .vx-pill.is-unknown {{
            background: #F4F7FA;
            color: #5E7388;
            border: 1px solid #D5E0E8;
        }}
        .vx-pill.is-denied {{
            background: #FDECEC;
            color: #9B2C2C;
            border: 1px solid #F0C2C2;
        }}
        .vx-patient-note {{
            background: #F3F9FD;
            border: 1px solid #D5E6F2;
            border-radius: 12px;
            padding: 0.55rem 0.7rem;
            margin-top: 0.45rem;
        }}
        .vx-patient-note strong {{
            color: #10233F;
        }}
        .vx-patient-note p {{
            color: #1A3148;
            white-space: pre-wrap;
            margin: 0.25rem 0 0;
        }}
        .vx-intake-alert {{
            color: #9B2C2C;
            font-size: 0.78rem;
            font-weight: 700;
            margin: 0 0 0.35rem;
        }}
        .st-key-confirm_transcript button,
        .st-key-intake_proceed button,
        .st-key-start_recording button {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 800;
        }}
        .st-key-edit_transcript button,
        .st-key-stop_recording button,
        .st-key-intake_back button,
        .st-key-intake_cancel button,
        .st-key-add_missing button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 700;
        }}
        .st-key-symptom_transcript textarea {{
            border: 1px solid #D5E3EE !important;
            border-radius: 12px !important;
            color: #10233F;
        }}
        .vx-camera-meta {{
            display: flex;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 0.4rem 0.7rem;
            color: #5E7388;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .vx-cam-pill {{
            border-radius: 999px;
            padding: 0.18rem 0.6rem;
            background: #F4F7FA;
            color: #5E7388;
        }}
        .vx-cam-pill.is-on {{
            background: #E5F8EF;
            color: #0E7A45;
        }}
        .vx-cam-pill.is-saved {{
            background: #E7F4FC;
            color: #145A94;
        }}
        .vx-cam-steps {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.7rem 1rem;
            list-style: none;
            margin: 0.2rem 0 1rem;
            padding: 0.7rem 0;
            border-top: 1px solid #E6EEF5;
            border-bottom: 1px solid #E6EEF5;
        }}
        .vx-cam-step {{
            display: flex;
            align-items: center;
            gap: 0.35rem;
            color: #8AA0B4;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .vx-cam-step span {{
            width: 1.4rem;
            height: 1.4rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border: 1px solid #D5E3EE;
            background: #ffffff;
        }}
        .vx-cam-step.is-done span {{
            background: #1B8FD0;
            border-color: #1B8FD0;
            color: #ffffff;
        }}
        .vx-cam-step.is-current {{
            color: #145A94;
        }}
        .vx-cam-step.is-current span {{
            background: #E7F8FB;
            border: 3px solid #1ECAD3;
            color: #145A94;
        }}
        .st-key-rash_preview {{
            position: relative;
            background: #F4FBFD;
            border: 1px solid #D7EEF5;
            border-radius: 16px;
            padding: 0.8rem 0.8rem 0.4rem;
            margin-bottom: 0.55rem;
        }}
        .vx-brackets {{
            pointer-events: none;
            position: absolute;
            left: 18%;
            right: 18%;
            top: 22%;
            bottom: 28%;
        }}
        .vx-brackets i {{
            position: absolute;
            width: 28px;
            height: 28px;
            border: 3px solid #1ECAD3;
        }}
        .vx-brackets .tl {{ top: 0; left: 0; border-right: 0; border-bottom: 0; }}
        .vx-brackets .tr {{ top: 0; right: 0; border-left: 0; border-bottom: 0; }}
        .vx-brackets .bl {{ bottom: 0; left: 0; border-right: 0; border-top: 0; }}
        .vx-brackets .br {{ bottom: 0; right: 0; border-left: 0; border-top: 0; }}
        .vx-cam-badge {{
            display: inline-block;
            background: #E7F4FC;
            color: #145A94;
            border-radius: 999px;
            padding: 0.2rem 0.65rem;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            margin-bottom: 0.45rem;
        }}
        .vx-cam-badge.is-live {{
            background: #E5F8EF;
            color: #0E7A45;
        }}
        .vx-cam-position {{
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            margin: 0 0 0.4rem;
        }}
        .vx-cam-denied {{
            background: #FFF8EC;
            color: #8A5A12;
            border-radius: 12px;
            padding: 0.8rem;
            min-height: 140px;
        }}
        .vx-cam-quality {{
            color: #0E7A45;
            background: #E5F8EF;
            border-radius: 10px;
            padding: 0.4rem 0.65rem;
            font-size: 0.82rem;
            font-weight: 700;
        }}
        .vx-cam-card {{
            border: 1px solid #D5E6F2;
            border-radius: 16px;
            padding: 0.8rem 0.9rem;
            margin-bottom: 0.7rem;
            background: #ffffff;
        }}
        .vx-cam-card h3 {{
            color: #10233F;
            font-size: 0.92rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.4rem;
        }}
        .vx-cam-card p {{
            color: #1A3148;
            font-size: 0.86rem;
            margin: 0;
        }}
        .vx-cam-card.is-privacy {{
            background: #F3FBFD;
        }}
        .vx-lock {{
            width: 18px;
            height: 18px;
            vertical-align: -3px;
            margin-right: 0.35rem;
        }}
        .vx-cam-guide {{
            list-style: none;
            margin: 0;
            padding: 0;
        }}
        .vx-cam-guide li {{
            display: flex;
            gap: 0.45rem;
            color: #1A3148;
            font-size: 0.86rem;
            margin: 0.35rem 0;
        }}
        .vx-cam-guide span {{
            color: #145A94;
            font-weight: 800;
        }}
        .vx-cam-timer {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            text-align: right;
            margin: 0 0 0.35rem;
        }}
        .st-key-camera_confirm button:not(:disabled) {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 800;
        }}
        .st-key-camera_confirm button:disabled {{
            background: #E6EEF5 !important;
            color: #8AA0B4 !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 800;
        }}
        .st-key-camera_retake button,
        .st-key-camera_back button,
        .st-key-camera_cancel button,
        .st-key-camera_help button,
        .st-key-camera_retry button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 700;
        }}
        .vx-triage-meta {{
            display: flex;
            justify-content: flex-end;
            flex-wrap: wrap;
            gap: 0.35rem 0.9rem;
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin-bottom: 0.35rem;
        }}
        .vx-triage-lang {{
            display: inline-flex;
            align-items: center;
            gap: 0.3rem;
            border: 1px solid #D5E3EE;
            border-radius: 999px;
            padding: 0.28rem 0.7rem;
            color: #10233F;
            font-size: 0.78rem;
            font-weight: 700;
            background: #ffffff;
        }}
        .vx-triage-lang svg,
        .vx-triage-battery svg {{
            width: 16px;
            height: 16px;
        }}
        .vx-triage-battery {{
            display: inline-flex;
            align-items: center;
            color: #5E7388;
        }}
        .st-key-triage_help button {{
            background: #ffffff !important;
            color: #145A94 !important;
            border: 1px solid #D5E3EE !important;
            border-radius: 999px !important;
            min-height: 36px;
            min-width: 36px;
            padding: 0.15rem 0.45rem !important;
        }}
        .vx-triage-steps {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            gap: 0.35rem 0.15rem;
            list-style: none;
            margin: 0.35rem 0 0.8rem;
            padding: 0.65rem 0.1rem;
            border-top: 1px solid #E6EEF5;
            border-bottom: 1px solid #E6EEF5;
        }}
        .vx-triage-step {{
            display: flex;
            align-items: center;
            gap: 0.3rem;
            color: #8AA0B4;
            font-size: 0.74rem;
            font-weight: 700;
        }}
        .vx-triage-step span {{
            width: 1.25rem;
            height: 1.25rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border: 1px solid #D5E3EE;
            background: #ffffff;
            font-size: 0.68rem;
        }}
        .vx-triage-step.is-done {{
            color: #0E7A45;
        }}
        .vx-triage-step.is-done span {{
            background: #12B981;
            border-color: #12B981;
            color: #ffffff;
        }}
        .vx-triage-step.is-current {{
            color: #0E7490;
            border-bottom: 2px solid #1ECAD3;
            padding-bottom: 0.12rem;
        }}
        .vx-triage-step.is-current span {{
            background: #E7F8FB;
            border: 2px solid #1ECAD3;
            color: #0E7490;
        }}
        .vx-triage-step:not(:last-child)::after {{
            content: "→";
            margin-left: 0.35rem;
            color: #8AA0B4;
            font-weight: 700;
        }}
        .vx-triage-banner {{
            display: flex;
            align-items: flex-start;
            gap: 0.75rem;
            background: #E8F8EF;
            border: 1px solid #B7E4C7;
            border-radius: 14px;
            padding: 0.8rem 0.9rem;
            margin-bottom: 0.85rem;
        }}
        .vx-triage-shield {{
            flex: 0 0 auto;
            width: 36px;
            height: 36px;
            border-radius: 999px;
            background: #12B981;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .vx-triage-shield svg {{
            width: 22px;
            height: 22px;
        }}
        .vx-triage-banner-copy {{
            flex: 1 1 auto;
            min-width: 0;
        }}
        .vx-triage-banner h2 {{
            color: #0E7A45;
            font-size: 0.92rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            margin: 0 0 0.25rem;
        }}
        .vx-triage-banner p {{
            color: #1A3148;
            font-size: 0.82rem;
            margin: 0 0 0.4rem;
        }}
        .vx-triage-demo {{
            display: inline-block;
            background: #FFF4D6;
            color: #8A5A12;
            border-radius: 999px;
            padding: 0.16rem 0.55rem;
            font-size: 0.72rem;
            font-weight: 800;
        }}
        .vx-triage-protocol {{
            flex: 0 0 auto;
            background: #ffffff;
            color: #0E7A45;
            border: 1px solid #B7E4C7;
            border-radius: 999px;
            padding: 0.22rem 0.55rem;
            font-size: 0.68rem;
            font-weight: 800;
            letter-spacing: 0.03em;
        }}
        .vx-triage-card {{
            border: 1px solid #D5E6F2;
            border-radius: 16px;
            padding: 0.85rem 0.95rem 0.7rem;
            background: #ffffff;
            margin-bottom: 0.7rem;
        }}
        .vx-triage-card h3 {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.45rem;
        }}
        .vx-triage-card h4 {{
            color: #10233F;
            font-size: 0.86rem;
            font-weight: 800;
            margin: 0.55rem 0 0.3rem;
        }}
        .vx-triage-patient,
        .vx-triage-intro {{
            color: #1A3148;
            font-size: 0.86rem;
            margin: 0;
        }}
        .vx-triage-sample {{
            color: #8A5A12;
            background: #FFF8EC;
            border-radius: 8px;
            padding: 0.35rem 0.5rem;
            font-size: 0.75rem;
            font-weight: 700;
            margin: 0.45rem 0 0.2rem;
        }}
        .vx-triage-checks {{
            list-style: none;
            margin: 0;
            padding: 0;
        }}
        .vx-triage-checks li {{
            display: flex;
            gap: 0.4rem;
            align-items: flex-start;
            color: #1A3148;
            font-size: 0.82rem;
            margin: 0.32rem 0;
        }}
        .vx-triage-checks i {{
            color: #12B981;
            font-style: normal;
            font-weight: 800;
        }}
        .vx-triage-checks b {{
            color: #0E7A45;
        }}
        .vx-triage-pathway {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            margin: 0.7rem 0 0.15rem;
        }}
        .vx-triage-test {{
            display: flex;
            gap: 0.7rem;
            border-top: 1px solid #E6EEF5;
            padding: 0.7rem 0 0.15rem;
            margin-top: 0.45rem;
        }}
        .vx-triage-icon {{
            flex: 0 0 auto;
            width: 42px;
            height: 42px;
            border-radius: 999px;
            background: #E7F6FB;
            display: flex;
            align-items: center;
            justify-content: center;
        }}
        .vx-triage-icon svg {{
            width: 22px;
            height: 22px;
        }}
        .vx-triage-test h4 {{
            margin: 0 0 0.2rem;
            font-size: 0.86rem;
        }}
        .vx-triage-test p {{
            color: #5E7388;
            font-size: 0.78rem;
            margin: 0.12rem 0;
        }}
        .vx-triage-device {{
            color: #1A3148 !important;
            margin-top: 0.28rem !important;
        }}
        .vx-triage-demo-pill {{
            display: inline-block;
            background: #FFF4D6;
            color: #8A5A12;
            border-radius: 999px;
            padding: 0.08rem 0.45rem;
            font-size: 0.68rem;
            letter-spacing: 0.04em;
        }}
        .vx-triage-note {{
            color: #5E7388;
            font-size: 0.75rem;
            text-align: center;
            margin: 0;
        }}
        .vx-triage-note b {{
            color: #8A5A12;
        }}
        .vx-triage-estimate {{
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 700;
            text-align: center;
            margin: 0.28rem 0 0;
        }}
        .st-key-triage_start button {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-triage_back button,
        .st-key-triage_cancel button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 700;
        }}
        .vx-keycaps {{
            overflow-wrap: break-word;
        }}
        .st-key-execution_header {{
            background: #10233F;
            border-radius: 14px;
            padding: 0.75rem 0.9rem 0.45rem;
            margin-bottom: 0.8rem;
        }}
        .st-key-execution_header .vx-name,
        .st-key-execution_header .vx-tag,
        .st-key-execution_header .vx-exec-meta,
        .st-key-execution_header .vx-exec-step {{
            color: #ffffff;
        }}
        .st-key-execution_header .vx-tag {{
            color: #C5D4E4;
        }}
        .st-key-execution_header img {{
            background: #ffffff;
            border-radius: 10px;
            padding: 4px;
        }}
        .vx-exec-meta {{
            display: flex;
            flex-wrap: wrap;
            justify-content: flex-end;
            gap: 0.25rem 0.7rem;
            font-size: 0.75rem;
            font-weight: 700;
            text-align: right;
        }}
        .vx-exec-step-label {{
            width: 100%;
            color: #7EE7F0;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.03em;
        }}
        .vx-exec-lang {{
            border: 1px solid #8AA4B8;
            border-radius: 999px;
            padding: 0.12rem 0.5rem;
        }}
        .st-key-execution_help button {{
            background: transparent !important;
            color: #ffffff !important;
            border: 1px solid #8AA4B8 !important;
            border-radius: 999px !important;
            font-weight: 700;
        }}
        .vx-exec-steps {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 0.2rem;
            list-style: none;
            margin: 0.55rem 0 0.15rem;
            padding: 0.45rem 0 0.2rem;
            border-top: 1px solid rgba(255, 255, 255, 0.16);
        }}
        .vx-exec-step {{
            display: flex;
            align-items: center;
            gap: 0.28rem;
            color: #9BB0C4;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        .vx-exec-step span {{
            width: 1.15rem;
            height: 1.15rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border: 1px solid #8AA4B8;
            font-size: 0.66rem;
        }}
        .vx-exec-step.is-done {{
            color: #8EE0C0;
        }}
        .vx-exec-step.is-done span {{
            background: #12B981;
            border-color: #12B981;
            color: #ffffff;
        }}
        .vx-exec-step.is-current {{
            color: #7EE7F0;
            border-bottom: 2px solid #1ECAD3;
        }}
        .vx-exec-step.is-current span {{
            border-color: #1ECAD3;
            color: #7EE7F0;
        }}
        .vx-exec-step:not(:last-child)::after {{
            content: "→";
            margin-left: 0.28rem;
            color: #8AA4B8;
        }}
        .vx-exec-kicker {{
            color: #5E7388;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            margin: 0;
        }}
        .vx-exec-title {{
            color: #10233F;
            font-size: 1.05rem;
            font-weight: 800;
            margin: 0.15rem 0 0.25rem;
        }}
        .vx-exec-intro {{
            color: #5E7388;
            font-size: 0.82rem;
            margin: 0 0 0.55rem;
        }}
        .vx-exec-guide {{
            display: flex;
            gap: 0.6rem;
            border: 1px solid #D5E6F2;
            border-radius: 12px;
            padding: 0.55rem 0.7rem;
            margin-bottom: 0.45rem;
            background: #ffffff;
        }}
        .vx-exec-guide.is-done {{
            background: #F3FBF7;
        }}
        .vx-exec-guide.is-active {{
            border: 2px solid #1ECAD3;
            background: #F3FBFD;
        }}
        .vx-exec-guide h3 {{
            color: #10233F;
            font-size: 0.86rem;
            font-weight: 800;
            margin: 0 0 0.15rem;
        }}
        .vx-exec-guide h3 b {{
            color: #0E7A45;
            font-size: 0.72rem;
        }}
        .vx-exec-guide h3 b.is-wait {{
            color: #8A5A12;
        }}
        .vx-exec-guide p {{
            color: #1A3148;
            font-size: 0.8rem;
            margin: 0;
        }}
        .vx-exec-num {{
            flex: 0 0 auto;
            width: 1.5rem;
            height: 1.5rem;
            border-radius: 999px;
            background: #E7F6FB;
            color: #145A94;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
            font-size: 0.78rem;
        }}
        .vx-exec-guide.is-done .vx-exec-num {{
            background: #12B981;
            color: #ffffff;
        }}
        .vx-exec-poses {{
            display: flex;
            gap: 0.6rem;
            margin-top: 0.4rem;
        }}
        .vx-exec-poses figure {{
            flex: 1;
            margin: 0;
            text-align: center;
            background: #F4FBFD;
            border-radius: 12px;
            padding: 0.45rem 0.3rem;
        }}
        .vx-exec-poses svg {{
            width: 28px;
            height: 28px;
        }}
        .vx-exec-poses figcaption {{
            color: #10233F;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        .vx-exec-read {{
            border: 1px solid #D5E6F2;
            border-radius: 14px;
            padding: 0.7rem 0.8rem;
            margin-bottom: 0.55rem;
            background: #ffffff;
        }}
        .vx-exec-read.is-pending {{
            background: #FFF8EC;
        }}
        .vx-exec-read h3 {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.25rem;
        }}
        .vx-exec-device,
        .vx-exec-read p,
        .vx-exec-read li {{
            color: #1A3148;
            font-size: 0.78rem;
            margin: 0.12rem 0;
        }}
        .vx-exec-value strong {{
            color: #10233F;
            font-size: 1.45rem;
            font-weight: 800;
        }}
        .vx-exec-value span {{
            color: #145A94;
            font-weight: 800;
        }}
        .vx-exec-demo {{
            display: inline-block;
            background: #FFF4D6;
            color: #8A5A12;
            border-radius: 999px;
            padding: 0.12rem 0.5rem;
            font-size: 0.68rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            margin-right: 0.35rem;
        }}
        .vx-exec-ok {{
            display: inline-block;
            background: #E5F8EF;
            color: #0E7A45;
            border-radius: 999px;
            padding: 0.12rem 0.5rem;
            font-size: 0.68rem;
            font-weight: 800;
        }}
        .vx-exec-honest {{
            color: #8A5A12 !important;
            font-weight: 700;
        }}
        .vx-exec-read ul {{
            margin: 0.35rem 0 0;
            padding-left: 1rem;
        }}
        .vx-exec-banner {{
            display: flex;
            gap: 0.6rem;
            background: #E8F8EF;
            border: 1px solid #B7E4C7;
            border-radius: 12px;
            padding: 0.7rem 0.8rem;
            margin-top: 0.2rem;
        }}
        .vx-exec-banner span {{
            color: #0E7A45;
            font-weight: 800;
        }}
        .vx-exec-banner h3 {{
            color: #0E7A45;
            font-size: 0.82rem;
            font-weight: 800;
            margin: 0 0 0.2rem;
        }}
        .vx-exec-banner p,
        .vx-exec-banner b {{
            color: #1A3148;
            font-size: 0.78rem;
            margin: 0;
        }}
        .vx-exec-banner b {{
            display: inline-block;
            margin-top: 0.3rem;
            color: #8A5A12;
        }}
        .vx-exec-banner.is-wait {{
            background: #FFF8EC;
            border-color: #F3D7A1;
        }}
        .vx-exec-notice {{
            color: #8A5A12;
            font-size: 0.75rem;
            font-weight: 700;
            text-align: center;
            margin: 0;
        }}
        .st-key-execution_proceed button:not(:disabled) {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-execution_proceed button:disabled {{
            background: #E6EEF5 !important;
            color: #8AA0B4 !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-execution_cancel button,
        .st-key-execution_repeat button,
        .st-key-execution_sample button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 12px !important;
            min-height: 46px;
            font-weight: 700;
        }}
        .vx-sum-step {{
            color: #10233F;
            font-size: 1rem;
            font-weight: 800;
            text-align: center;
            margin: 0;
        }}
        .vx-sum-steps {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 0.45rem;
            list-style: none;
            margin: 0.45rem 0;
            padding: 0.45rem 0;
            border-top: 1px solid #E6EEF5;
            border-bottom: 1px solid #E6EEF5;
        }}
        .vx-sum-steps .vx-sum-step {{
            display: flex;
            align-items: center;
            gap: 0.28rem;
            color: #8AA0B4;
            font-size: 0.72rem;
            font-weight: 700;
            text-align: left;
        }}
        .vx-sum-steps .vx-sum-step span {{
            width: 1.15rem;
            height: 1.15rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            background: #12B981;
            color: #ffffff;
            font-size: 0.66rem;
        }}
        .vx-sum-steps .vx-sum-step.is-current {{
            color: #0E7490;
            border-bottom: 2px solid #1ECAD3;
        }}
        .vx-sum-steps .vx-sum-step.is-current span {{
            background: #E7F8FB;
            color: #0E7490;
            border: 2px solid #1ECAD3;
        }}
        .vx-sum-meta {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.3rem 0.8rem;
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 700;
            margin-bottom: 0.7rem;
        }}
        .vx-sum-card {{
            border: 1px solid #D5E6F2;
            border-radius: 16px;
            padding: 0.8rem 0.9rem;
            margin-bottom: 0.7rem;
            background: #ffffff;
        }}
        .vx-sum-card h3 {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.4rem;
        }}
        .vx-sum-card h4 {{
            color: #145A94;
            font-size: 0.86rem;
            font-weight: 800;
            margin: 0 0 0.35rem;
        }}
        .vx-sum-card p,
        .vx-sum-next li {{
            color: #1A3148;
            font-size: 0.82rem;
            margin: 0.28rem 0;
        }}
        .st-key-summary_interpret {{
            background: #F3FBFD;
            border: 1px solid #B7E4F2;
            border-radius: 16px;
            padding: 0.8rem 0.9rem;
            margin-bottom: 0.7rem;
        }}
        .vx-sum-heading {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.4rem;
        }}
        .vx-sum-ai-copy p {{
            color: #1A3148;
            font-size: 0.82rem;
            margin: 0.28rem 0;
        }}
        .vx-sum-sample {{
            color: #8A5A12 !important;
            background: #FFF8EC;
            border-radius: 8px;
            padding: 0.35rem 0.5rem;
            font-size: 0.75rem !important;
            font-weight: 700;
        }}
        .vx-sum-badge {{
            display: inline-block;
            background: #E7F4FC;
            color: #145A94 !important;
            border-radius: 999px;
            padding: 0.16rem 0.55rem;
            font-size: 0.72rem !important;
            font-weight: 800;
            letter-spacing: 0.03em;
        }}
        .vx-sum-strip {{
            background: #E7F4FC;
            color: #145A94 !important;
            border-radius: 8px;
            padding: 0.35rem 0.5rem;
            font-size: 0.72rem !important;
            font-weight: 800;
        }}
        .vx-sum-strip.is-alert {{
            background: #E7F8FB;
            color: #0E7490 !important;
        }}
        .vx-sum-demo {{
            display: inline-block;
            background: #FFF4D6;
            color: #8A5A12;
            border-radius: 999px;
            padding: 0.08rem 0.45rem;
            font-size: 0.68rem;
            font-weight: 800;
        }}
        .vx-sum-disclaimer {{
            font-weight: 700;
        }}
        .vx-sum-fine,
        .vx-sum-wait {{
            color: #5E7388 !important;
            font-size: 0.75rem !important;
        }}
        .vx-sum-nophoto {{
            background: #F4F7FA;
            color: #5E7388;
            border: 1px dashed #8AA4B8;
            border-radius: 12px;
            padding: 1rem 0.6rem;
            text-align: center;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .vx-sum-next {{
            margin: 0.2rem 0 0.4rem;
            padding-left: 1.2rem;
        }}
        .vx-sum-exit {{
            color: #5E7388;
            font-size: 0.78rem;
            margin: 0.2rem 0 0.55rem;
        }}
        .vx-sum-exit b {{
            color: #8A5A12;
        }}
        .st-key-summary_finish button {{
            background: #10233F !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-summary_print button,
        .st-key-summary_back button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 700;
        }}
        .st-key-summary_qr button:disabled {{
            background: #E6EEF5 !important;
            color: #8AA0B4 !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 700;
        }}
        .vx-close-meta {{
            text-align: right;
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 700;
        }}
        .vx-close-meta span {{
            display: block;
            margin-top: 0.15rem;
        }}
        .vx-close-screen {{
            color: #10233F;
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.03em;
        }}
        .vx-close-thanks {{
            color: #10233F;
            font-size: 1.35rem;
            font-weight: 800;
            text-align: center;
            margin: 0.4rem 0 0.3rem;
        }}
        .vx-close-sub {{
            color: #5E7388;
            text-align: center;
            font-size: 0.95rem;
            margin: 0 0 0.8rem;
        }}
        .vx-close-privacy {{
            display: flex;
            gap: 0.7rem;
            align-items: flex-start;
            background: #E7F8FB;
            border: 1px solid #B7E4F2;
            border-radius: 14px;
            padding: 0.8rem 0.9rem;
            margin-bottom: 0.8rem;
        }}
        .vx-close-check {{
            flex: 0 0 auto;
            width: 28px;
            height: 28px;
            border-radius: 999px;
            background: #12B981;
            color: #ffffff;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-weight: 800;
        }}
        .vx-close-privacy h3 {{
            color: #0E7490;
            font-size: 0.95rem;
            font-weight: 800;
            margin: 0 0 0.25rem;
        }}
        .vx-close-privacy p {{
            color: #1A3148;
            font-size: 0.82rem;
            margin: 0;
        }}
        .vx-close-cards {{
            display: flex;
            gap: 0.7rem;
            margin-bottom: 0.9rem;
        }}
        .vx-close-card {{
            flex: 1;
            border: 1px solid #D5E6F2;
            border-radius: 14px;
            padding: 0.75rem 0.7rem;
            text-align: center;
            background: #ffffff;
        }}
        .vx-close-card svg {{
            width: 28px;
            height: 28px;
        }}
        .vx-close-card h3 {{
            color: #10233F;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            margin: 0.35rem 0 0.2rem;
        }}
        .vx-close-card b {{
            display: inline-block;
            background: #FFF4D6;
            color: #8A5A12;
            border-radius: 999px;
            padding: 0.12rem 0.5rem;
            font-size: 0.72rem;
        }}
        .vx-close-card p {{
            color: #5E7388;
            font-size: 0.78rem;
            margin: 0.35rem 0 0;
        }}
        .vx-close-timer {{
            color: #5E7388;
            font-size: 0.75rem;
            text-align: center;
            margin: 0.35rem 0 0;
        }}
        .vx-close-timer b {{
            color: #8A5A12;
        }}
        .vx-close-foot {{
            color: #5E7388;
            font-size: 0.78rem;
            text-align: center;
            margin: 0.8rem 0 0.4rem;
        }}
        .vx-close-steps {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 0.7rem;
            list-style: none;
            margin: 0;
            padding: 0;
            justify-content: center;
        }}
        .vx-close-steps li {{
            display: flex;
            align-items: center;
            gap: 0.28rem;
            color: #0E7A45;
            font-size: 0.75rem;
            font-weight: 700;
        }}
        .vx-close-steps span {{
            width: 1.15rem;
            height: 1.15rem;
            border-radius: 999px;
            background: #12B981;
            color: #ffffff;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 0.66rem;
        }}
        .st-key-closure_home button {{
            background: linear-gradient(90deg, #1B7FE0 0%, #1ECAD3 100%) !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-closure_next button {{
            background: #1E3454 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 12px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-closure_after_print {{
            display: none !important;
        }}
        .st-key-fallback_header {{
            background: #10233F;
            border-radius: 14px;
            padding: 0.75rem 0.9rem 0.45rem;
            margin-bottom: 0.75rem;
        }}
        .st-key-fallback_header .vx-name,
        .st-key-fallback_header .vx-fb-screen,
        .st-key-fallback_header .vx-fb-meta,
        .st-key-fallback_header .vx-fb-step {{
            color: #ffffff;
        }}
        .st-key-fallback_header .vx-tag {{
            color: #C5D4E4;
        }}
        .st-key-fallback_header img {{
            background: #ffffff;
            border-radius: 10px;
            padding: 4px;
        }}
        .vx-fb-screen {{
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            line-height: 1.3;
            margin-top: 0.28rem;
        }}
        .vx-fb-meta {{
            display: flex;
            flex-direction: column;
            align-items: flex-end;
            gap: 0.12rem;
            font-size: 0.75rem;
            font-weight: 700;
            text-align: right;
        }}
        .vx-fb-steps {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 0.55rem;
            list-style: none;
            margin: 0.55rem 0 0.1rem;
            padding: 0.45rem 0 0.15rem;
            border-top: 1px solid rgba(255, 255, 255, 0.16);
        }}
        .vx-fb-step {{
            display: flex;
            align-items: center;
            gap: 0.28rem;
            color: #9BB0C4;
            font-size: 0.72rem;
            font-weight: 700;
        }}
        .vx-fb-step span {{
            width: 1.15rem;
            height: 1.15rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            border: 1px solid #8AA4B8;
            font-size: 0.66rem;
        }}
        .vx-fb-step.is-done span {{
            background: #12B981;
            border-color: #12B981;
            color: #ffffff;
        }}
        .vx-fb-step.is-current {{
            color: #F6C56B;
            border-bottom: 2px solid #F6A21C;
        }}
        .vx-fb-step.is-current span {{
            background: #F6A21C;
            border-color: #F6A21C;
            color: #10233F;
        }}
        .vx-fb-banner {{
            display: flex;
            align-items: center;
            gap: 0.75rem;
            background: #FFEECB;
            border: 1px solid #F0D08A;
            border-radius: 12px;
            padding: 0.7rem 0.85rem;
            margin-bottom: 0.85rem;
        }}
        .vx-fb-warn {{
            width: 28px;
            height: 28px;
            flex: 0 0 auto;
        }}
        .vx-fb-banner-copy h2 {{
            color: #8A5A12;
            font-size: 0.95rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.15rem;
        }}
        .vx-fb-banner-copy p {{
            color: #6B4A16;
            font-size: 0.82rem;
            margin: 0;
        }}
        .vx-fb-mode {{
            margin-left: auto;
            flex: 0 0 auto;
            background: #ffffff;
            color: #8A5A12;
            border: 1px solid #E6C27A;
            border-radius: 999px;
            padding: 0.28rem 0.65rem;
            font-size: 0.68rem;
            font-weight: 800;
            letter-spacing: 0.03em;
        }}
        .vx-fb-section {{
            color: #10233F;
            font-size: 0.78rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0 0 0.45rem;
        }}
        .st-key-fallback_photo_card,
        .st-key-fallback_analyzer_card {{
            background: #ffffff;
            border: 1px solid #D5E6F2;
            border-top: 4px solid #10233F;
            border-radius: 12px;
            padding: 0.75rem 0.85rem 0.65rem;
        }}
        .vx-fb-card-title {{
            color: #10233F;
            font-size: 0.92rem;
            font-weight: 800;
            margin: 0 0 0.25rem;
        }}
        .vx-fb-intro,
        .vx-fb-note {{
            color: #1A3148;
            font-size: 0.82rem;
            margin: 0 0 0.55rem;
        }}
        .vx-fb-demo-label {{
            color: #8A5A12;
            background: #FFF8EC;
            border-radius: 8px;
            padding: 0.28rem 0.45rem;
            font-size: 0.72rem;
            font-weight: 700;
            margin: 0.35rem 0 0;
        }}
        .vx-fb-quality {{
            background: #FFF6E4;
            border: 1px solid #F0D08A;
            border-radius: 12px;
            padding: 0.65rem 0.7rem;
        }}
        .vx-fb-quality h3 {{
            color: #8A5A12;
            font-size: 0.78rem;
            font-weight: 800;
            margin: 0 0 0.4rem;
        }}
        .vx-fb-quality ul {{
            list-style: none;
            margin: 0;
            padding: 0;
        }}
        .vx-fb-quality li {{
            display: flex;
            gap: 0.4rem;
            color: #1A3148;
            font-size: 0.75rem;
            margin: 0.35rem 0;
        }}
        .vx-fb-x {{
            color: #ffffff;
            background: #DC2626;
            width: 1rem;
            height: 1rem;
            border-radius: 999px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            font-size: 0.75rem;
            font-weight: 800;
            flex: 0 0 auto;
            margin-top: 0.1rem;
        }}
        .vx-fb-fine {{
            color: #5E7388;
            font-size: 0.75rem;
            margin: 0.25rem 0 0.45rem;
        }}
        .vx-fb-status {{
            color: #8A5A12;
            background: #FFF4D6;
            border-radius: 8px;
            padding: 0.35rem 0.5rem;
            font-size: 0.75rem;
            font-weight: 800;
        }}
        .vx-fb-offline {{
            display: flex;
            gap: 0.65rem;
            background: #FFF6E4;
            border: 1px solid #F0D08A;
            border-radius: 12px;
            padding: 0.65rem 0.7rem;
            margin-bottom: 0.7rem;
        }}
        .vx-fb-offline h3 {{
            color: #8A5A12;
            font-size: 0.78rem;
            font-weight: 800;
            margin: 0 0 0.2rem;
        }}
        .vx-fb-offline p {{
            color: #1A3148;
            font-size: 0.78rem;
            margin: 0.15rem 0;
        }}
        .vx-fb-plug {{
            width: 28px;
            height: 28px;
            flex: 0 0 auto;
        }}
        .st-key-fallback_manual_card,
        .st-key-fallback_defer_card {{
            border: 1px solid #D5E6F2;
            border-radius: 12px;
            padding: 0.65rem 0.7rem 0.55rem;
            margin-bottom: 0.35rem;
        }}
        .st-key-fallback_manual_card {{
            background: #F3F9FE;
        }}
        .st-key-fallback_defer_card {{
            background: #F4FBF6;
            border-color: #B7E0C4;
        }}
        .vx-fb-option-title {{
            color: #10233F;
            font-size: 0.78rem;
            font-weight: 800;
            margin: 0.25rem 0;
        }}
        .vx-fb-option-copy,
        .vx-fb-sub {{
            color: #1A3148;
            font-size: 0.75rem;
            margin: 0.15rem 0 0.35rem;
        }}
        .vx-fb-mini {{
            width: 22px;
            height: 22px;
        }}
        .vx-fb-recommend,
        .vx-fb-deferred {{
            display: inline-block;
            border-radius: 999px;
            padding: 0.12rem 0.45rem;
            font-size: 0.66rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            margin: 0.15rem 0.25rem 0.15rem 0;
        }}
        .vx-fb-recommend {{
            background: #E7F8EE;
            color: #0E7A45;
        }}
        .vx-fb-deferred,
        .vx-fb-saved b {{
            background: #FFF4D6;
            color: #8A5A12;
        }}
        .vx-fb-saved {{
            color: #1A3148;
            background: #FFF8EC;
            border-radius: 8px;
            padding: 0.45rem 0.5rem;
            font-size: 0.75rem;
            margin-top: 0.35rem;
        }}
        .vx-fb-saved b {{
            border-radius: 999px;
            padding: 0.08rem 0.4rem;
        }}
        .vx-fb-rmp {{
            color: #5E7388;
            font-size: 0.75rem;
            margin: 0.55rem 0 0.15rem;
        }}
        .vx-fb-alert {{
            color: #B45309;
            font-size: 0.78rem;
            margin: 0 0 0.35rem;
        }}
        .vx-fb-proceed-note,
        .vx-fb-block {{
            color: #5E7388;
            font-size: 0.75rem;
            margin: 0.3rem 0 0;
        }}
        .vx-fb-block {{
            color: #8A5A12;
            font-weight: 700;
        }}
        .st-key-fallback_retake button {{
            background: #02B4D8 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 46px;
            font-weight: 800;
        }}
        .st-key-fallback_skip button,
        .st-key-fallback_manual button {{
            background: #1E3454 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 46px;
            font-weight: 800;
        }}
        .st-key-fallback_defer button,
        .st-key-fallback_cancel button,
        .st-key-fallback_help button,
        .st-key-fallback_emergency button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 10px !important;
            min-height: 44px;
            font-weight: 700;
        }}
        .st-key-fallback_proceed button {{
            background: #1286C2 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-fallback_proceed button:disabled {{
            background: #C5D0DA !important;
            color: #ffffff !important;
        }}
        .st-key-cp_header {{
            background: #10233F;
            border-radius: 14px;
            padding: 0.75rem 0.95rem 0.55rem;
            margin-bottom: 0.65rem;
        }}
        .st-key-cp_header .vx-cp-name {{
            color: #ffffff;
            font-size: 1.55rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            line-height: 1;
        }}
        .st-key-cp_header .vx-cp-tag {{
            color: #C5D4E4;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.03em;
            margin-top: 0.22rem;
        }}
        .vx-cp-person {{
            display: flex;
            justify-content: flex-end;
            align-items: flex-start;
            gap: 0.55rem;
            text-align: right;
            color: #ffffff;
        }}
        .vx-cp-bell {{
            width: 22px;
            height: 22px;
            flex: 0 0 22px;
            margin-top: 0.15rem;
        }}
        .vx-cp-person b,
        .vx-cp-person span {{
            display: block;
        }}
        .vx-cp-person span {{
            color: #D5E2EE;
            font-size: 0.75rem;
            font-weight: 600;
        }}
        .st-key-cp_tabbar {{
            background: #F7FAFC;
            border: 1px solid #E2EAF1;
            border-radius: 12px;
            padding: 0.15rem 0.25rem 0;
            margin: 0 0 0.8rem;
        }}
        .st-key-cp_tabbar button {{
            background: transparent !important;
            color: #5E7388 !important;
            border: none !important;
            border-bottom: 3px solid transparent !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            min-height: 44px;
            font-weight: 700;
        }}
        .st-key-cp_tabbar button[data-testid="stBaseButton-primary"] {{
            color: #10233F !important;
            border-bottom-color: #1B8FD0 !important;
        }}
        .st-key-cp_filters button {{
            border-radius: 999px !important;
            min-height: 34px;
            font-size: 0.78rem;
            font-weight: 700;
        }}
        .st-key-cp_filters button[data-testid="stBaseButton-secondary"] {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1px solid #C5D4E4 !important;
        }}
        .st-key-cp_filters button[data-testid="stBaseButton-primary"] {{
            background: #10233F !important;
            color: #ffffff !important;
            border: none !important;
        }}
        [class*="st-key-cp_card_"] {{
            border: 1px solid #D7E4EE;
            border-left: 4px solid #8AA4B8;
            border-radius: 12px;
            margin-top: 0.45rem;
            background: #ffffff;
            overflow: hidden;
        }}
        [class*="st-key-cp_card_urgent"] {{ border-left-color: #D64545; }}
        [class*="st-key-cp_card_medium"] {{ border-left-color: #E0A100; }}
        [class*="st-key-cp_card_routine"] {{ border-left-color: #1AA36A; }}
        [class*="st-key-cp_card_"][class*="_on"] {{
            border-color: #1B8FD0;
            box-shadow: 0 0 0 1px #1B8FD0;
            background: #F3F9FE;
        }}
        [class*="st-key-cp_open_"] button,
        [class*="st-key-cp_open_"] button p {{
            background: transparent !important;
            color: #10233F !important;
            border: none !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            text-align: left !important;
            white-space: pre-line !important;
            justify-content: flex-start !important;
            font-weight: 650;
            line-height: 1.35;
            min-height: 0;
        }}
        [class*="st-key-cp_open_"] button {{
            padding: 0.55rem 0.7rem !important;
            width: 100%;
        }}
        .vx-cp-queue-title,
        .vx-cp-review h2,
        .vx-cp-panel-head h2,
        .vx-cp-audit h2,
        .vx-cp-sub {{
            color: #10233F;
            font-size: 0.92rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            margin: 0.15rem 0 0.35rem;
        }}
        .vx-cp-note {{
            color: #5E7388;
            font-size: 0.75rem;
            margin: 0 0 0.45rem;
        }}
        .vx-cp-person b,
        .vx-cp-person span {{
            display: block;
        }}
        .vx-cp-person span {{
            color: #D5E2EE;
            font-size: 0.75rem;
            font-weight: 600;
        }}
        .vx-cp-review,
        .vx-cp-ai,
        .vx-cp-lab,
        .vx-cp-audit {{
            border: 1px solid #D7E4EE;
            border-radius: 12px;
            padding: 0.7rem 0.8rem;
            margin-bottom: 0.55rem;
            background: #ffffff;
        }}
        .vx-cp-review-top {{
            display: flex;
            justify-content: space-between;
            gap: 0.6rem;
        }}
        .vx-cp-review-top span,
        .vx-cp-review p,
        .vx-cp-review blockquote {{
            color: #1A3148;
            font-size: 0.78rem;
        }}
        .vx-cp-review h3 {{
            color: #10233F;
            font-size: 0.75rem;
            letter-spacing: 0.04em;
            margin: 0.45rem 0 0.2rem;
        }}
        .vx-cp-review h3 b,
        .vx-cp-lab h3 b,
        .vx-cp-panel-head b {{
            background: #E8F7EE;
            color: #067647;
            border-radius: 999px;
            padding: 0.08rem 0.4rem;
            font-size: 0.66rem;
            margin-left: 0.3rem;
        }}
        .vx-cp-review blockquote {{
            margin: 0;
            border-left: 3px solid #8AA4B8;
            padding-left: 0.55rem;
        }}
        .vx-cp-ai {{
            background: #F3FBFE;
        }}
        .vx-cp-ai-brand {{
            background: #E5F6FB;
            color: #0C6E8A;
            border-radius: 8px;
            padding: 0.35rem 0.5rem;
            font-weight: 800;
            font-size: 0.78rem;
        }}
        .vx-cp-bar {{
            height: 8px;
            background: #D7E6F0;
            border-radius: 999px;
            overflow: hidden;
            margin: 0.25rem 0 0.45rem;
        }}
        .vx-cp-bar span {{
            display: block;
            height: 100%;
            background: #1B8FD0;
        }}
        .vx-cp-warn {{
            background: #FFF4D6;
            color: #8A5A12;
            border-radius: 8px;
            padding: 0.4rem 0.5rem;
            font-size: 0.72rem;
            font-weight: 800;
        }}
        .vx-cp-panel-head {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 0.4rem;
        }}
        .vx-cp-lab h3 {{
            color: #10233F;
            font-size: 0.75rem;
            margin: 0 0 0.25rem;
        }}
        .vx-cp-lab strong,
        .vx-cp-lab span,
        .vx-cp-lab small {{
            display: block;
            color: #1A3148;
            font-size: 0.78rem;
        }}
        .vx-cp-lab small {{
            color: #5E7388;
            margin-top: 0.3rem;
        }}
        .vx-cp-audit li {{
            display: flex;
            align-items: flex-start;
            gap: 0.45rem;
            color: #3E5870;
            font-size: 0.74rem;
            margin: 0.28rem 0;
        }}
        .st-key-cp_header [data-testid="stIconMaterial"],
        .st-key-cp_header .material-symbols-rounded {{
            color: #ffffff;
            font-size: 22px;
        }}
        .st-key-cp_audit [data-testid="stIconMaterial"],
        .st-key-cp_audit .material-symbols-rounded {{
            color: #1B8FD0;
            font-size: 16px;
            vertical-align: text-bottom;
        }}
        .vx-cp-audit ol {{
            list-style: none;
            margin: 0.2rem 0 0;
            padding: 0;
        }}
        .st-key-cp_escalate button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 10px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-cp_refer button {{
            background: #1E3454 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-cp_approve button,
        .st-key-cp_next button {{
            background: #1286C2 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-ad_header {{
            background: #10233F;
            border-radius: 14px;
            padding: 0.75rem 0.95rem 0.6rem;
            margin-bottom: 0.65rem;
        }}
        .vx-ad-name {{
            color: #ffffff;
            font-size: 1.45rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            line-height: 1;
        }}
        .st-key-ad_header .vx-ad-tag,
        .vx-ad-person span {{
            color: #D5E2EE;
            font-size: 0.72rem;
            font-weight: 600;
            line-height: 1.35;
        }}
        .vx-ad-person b,
        .vx-ad-person span {{
            display: block;
        }}
        .vx-ad-person {{
            text-align: right;
        }}
        .vx-ad-person b {{
            color: #ffffff;
            margin-top: 0.35rem;
        }}
        .vx-ad-pill {{
            display: inline-block !important;
            background: #0E7A45;
            color: #ffffff !important;
            border-radius: 999px;
            padding: 0.18rem 0.55rem;
            font-size: 0.68rem !important;
            font-weight: 800;
            margin-left: 0.35rem;
        }}
        .vx-ad-demo {{
            display: inline-block !important;
            color: #B7F0CF !important;
            font-size: 0.68rem !important;
            font-weight: 800;
            margin-left: 0.35rem;
        }}
        .st-key-ad_tabbar {{
            background: #F7FAFC;
            border: 1px solid #E2EAF1;
            border-radius: 12px;
            padding: 0.15rem 0.2rem 0;
            margin: 0 0 0.75rem;
        }}
        .st-key-ad_tabbar button {{
            background: transparent !important;
            color: #5E7388 !important;
            border: none !important;
            border-bottom: 3px solid transparent !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            min-height: 42px;
            font-size: 0.74rem;
            font-weight: 700;
            white-space: normal !important;
        }}
        .st-key-ad_tabbar button[data-testid="stBaseButton-primary"] {{
            color: #10233F !important;
            border-bottom-color: #1B8FD0 !important;
        }}
        .vx-ad-section {{
            background: #10233F;
            color: #ffffff;
            border-radius: 10px;
            padding: 0.42rem 0.7rem;
            margin: 0.15rem 0 0.4rem;
            font-size: 0.74rem;
            font-weight: 800;
            letter-spacing: 0.02em;
        }}
        .vx-ad-note {{
            color: #5E7388;
            font-size: 0.72rem;
            margin: 0 0 0.4rem;
        }}
        [class*="st-key-ad_kpi_"] {{
            background: #ffffff;
            border: 1px solid #D7E4EE;
            border-radius: 12px;
            box-shadow: 0 4px 12px rgba(16, 42, 67, 0.06);
            min-height: 148px;
        }}
        .vx-ad-kpi b {{
            display: block;
            color: #10233F;
            font-size: 1.35rem;
            line-height: 1.1;
        }}
        .vx-ad-kpi em {{
            color: #0E7A45;
            font-style: normal;
            font-size: 0.66rem;
            font-weight: 800;
        }}
        .vx-ad-kpi strong,
        .vx-ad-kpi span {{
            display: block;
            color: #3E5870;
            font-size: 0.74rem;
            font-weight: 650;
        }}
        .vx-ad-spark {{
            display: flex;
            align-items: flex-end;
            gap: 3px;
            height: 28px;
            margin-top: 0.45rem;
        }}
        .vx-ad-spark i {{
            display: block;
            flex: 1;
            background: #1B8FD0;
            border-radius: 2px 2px 0 0;
            min-height: 4px;
        }}
        [class*="st-key-ad_dev_"] {{
            background: #ffffff;
            border: 1px solid #D7E4EE;
            border-left: 4px solid #0E7A45;
            border-radius: 12px;
            box-shadow: 0 3px 10px rgba(16, 42, 67, 0.05);
            padding: 0.35rem 0.45rem;
            margin-bottom: 0.4rem;
        }}
        [class*="st-key-ad_dev_"] .stMarkdown p {{
            color: #0E7A45;
            margin: 0;
        }}
        .vx-ad-device b,
        .vx-ad-device span,
        .vx-ad-device em {{
            display: block;
        }}
        .vx-ad-device b {{
            color: #10233F;
            font-size: 0.78rem;
        }}
        .vx-ad-device span,
        .vx-ad-device em {{
            color: #5E7388;
            font-size: 0.7rem;
            font-style: normal;
        }}
        .vx-ad-ready {{
            color: #0E7A45 !important;
            font-weight: 800;
        }}
        .vx-ad-card {{
            background: #F7FAFC;
            border: 1px solid #D7E4EE;
            border-radius: 12px;
            padding: 0.65rem 0.75rem;
            margin-bottom: 0.55rem;
        }}
        .vx-ad-card h3 {{
            color: #10233F;
            font-size: 0.82rem;
            margin: 0 0 0.25rem;
        }}
        .vx-ad-card p,
        .vx-ad-backup span {{
            color: #3E5870;
            font-size: 0.74rem;
            margin: 0.15rem 0;
        }}
        .vx-ad-backup span {{
            display: block;
        }}
        .vx-ad-bars {{
            list-style: none;
            margin: 0.35rem 0 0;
            padding: 0;
        }}
        .vx-ad-bars li {{
            margin: 0.4rem 0;
        }}
        .vx-ad-bars span {{
            display: block;
            color: #1A3148;
            font-size: 0.72rem;
            margin-bottom: 0.18rem;
        }}
        .vx-ad-bars i {{
            display: block;
            height: 8px;
            background: #1B8FD0;
            border-radius: 999px;
            max-width: 100%;
        }}
        .vx-ad-audit table {{
            width: 100%;
            border-collapse: collapse;
            font-size: 0.7rem;
            pointer-events: none;
        }}
        .vx-ad-audit th {{
            text-align: left;
            color: #ffffff;
            background: #10233F;
            padding: 0.35rem 0.4rem;
        }}
        .vx-ad-audit td {{
            color: #1A3148;
            background: #F7FAFC;
            border-bottom: 1px solid #E2EAF1;
            padding: 0.32rem 0.4rem;
            vertical-align: top;
        }}
        .vx-ad-audit p {{
            color: #5E7388;
            font-size: 0.72rem;
            margin: 0.15rem 0 0.45rem;
        }}
        .vx-ad-foot {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 0.9rem;
            border-top: 1px solid #E2EAF1;
            margin-top: 0.4rem;
            padding-top: 0.55rem;
        }}
        .vx-ad-foot span {{
            color: #5E7388;
            font-size: 0.7rem;
            font-weight: 650;
        }}
        .st-key-ad_export button,
        .st-key-ad_drill button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1.5px solid #8AA4B8 !important;
            border-radius: 10px !important;
            min-height: 42px;
            font-weight: 800;
        }}
        .st-key-ad_next button {{
            background: #1286C2 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 48px;
            font-weight: 800;
        }}
        .st-key-rm_brand {{
            background-color: #10233F;
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.04) 1px, transparent 1px),
                linear-gradient(90deg, rgba(255, 255, 255, 0.04) 1px, transparent 1px);
            background-size: 28px 28px;
            border-radius: 16px;
            padding: 1rem 1rem 0.8rem;
            min-height: 100%;
        }}
        .vx-rm-name {{
            color: #ffffff;
            font-size: 1.35rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            line-height: 1;
        }}
        .vx-rm-kicker,
        .vx-rm-brand p,
        .vx-rm-list li {{
            color: #D5E2EE;
            font-size: 0.78rem;
            line-height: 1.4;
        }}
        .vx-rm-brand h2 {{
            color: #ffffff;
            font-size: 1.35rem;
            line-height: 1.25;
            margin: 0.8rem 0 0.4rem;
        }}
        .vx-rm-card {{
            background: rgba(255, 255, 255, 0.06);
            border: 1px solid rgba(255, 255, 255, 0.14);
            border-radius: 12px;
            padding: 0.7rem 0.8rem;
            margin-top: 0.8rem;
        }}
        .vx-rm-card h3 {{
            color: #ffffff;
            font-size: 0.82rem;
            margin: 0 0 0.35rem;
        }}
        .vx-rm-list {{
            margin: 0;
            padding-left: 1rem;
        }}
        .vx-rm-card em,
        .vx-rm-nodes em {{
            color: #B7F0CF;
            font-style: normal;
            font-size: 0.68rem;
            font-weight: 800;
        }}
        .vx-rm-nodes {{
            color: #D5E2EE;
            font-size: 0.75rem;
            margin: 0.8rem 0 0.2rem;
        }}
        .st-key-rm_gate {{
            background: #ffffff;
            border: 1px solid #D7E4EE;
            border-radius: 16px;
            padding: 0.85rem 0.9rem 0.7rem;
            box-shadow: 0 4px 14px rgba(16, 42, 67, 0.05);
        }}
        .vx-rm-status b {{
            color: #0E7A45;
            font-size: 0.72rem;
        }}
        .vx-rm-status span,
        .vx-rm-version {{
            color: #5E7388;
            font-size: 0.7rem;
            font-weight: 700;
        }}
        .vx-rm-gate h2 {{
            color: #10233F;
            font-size: 1.2rem;
            margin: 0.4rem 0 0.2rem;
        }}
        .vx-rm-sub,
        .vx-rm-fine {{
            color: #5E7388;
            font-size: 0.78rem;
            margin: 0 0 0.55rem;
        }}
        .vx-rm-divider {{
            display: flex;
            align-items: center;
            gap: 0.5rem;
            color: #8AA0B4;
            font-size: 0.68rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0.7rem 0;
        }}
        .vx-rm-divider i {{
            flex: 1;
            height: 1px;
            background: #D7E4EE;
        }}
        .vx-rm-2fa {{
            background: #F4FAFC;
            border: 1px solid #D5E6F2;
            border-radius: 12px;
            padding: 0.6rem 0.7rem;
            margin: 0.35rem 0 0.5rem;
        }}
        .vx-rm-2fa b {{
            display: block;
            color: #10233F;
            font-size: 0.78rem;
        }}
        .vx-rm-2fa span,
        .vx-rm-result {{
            color: #3E5870;
            font-size: 0.74rem;
        }}
        .vx-rm-result {{
            display: block;
            background: #F3FBF6;
            border: 1px solid #B7E4C7;
            border-radius: 10px;
            padding: 0.55rem 0.7rem;
            margin: 0.45rem 0;
        }}
        .vx-rm-foot {{
            color: #5E7388;
            font-size: 0.72rem;
            margin: 0.8rem 0 0.2rem;
        }}
        .st-key-rm_sso button,
        .st-key-rm_submit button {{
            background: #1286C2 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            min-height: 46px;
            font-weight: 800;
        }}
        .st-key-rm_toggle_password button,
        .st-key-rm_forgot button {{
            background: transparent !important;
            color: #1B8FD0 !important;
            border: none !important;
            box-shadow: none !important;
            min-height: 32px;
            font-weight: 700;
            text-align: left !important;
            justify-content: flex-start !important;
        }}
        .st-key-rq_header {{
            background: #10233F;
            border-radius: 14px;
            padding: 0.7rem 0.9rem 0.55rem;
            margin-bottom: 0.15rem;
        }}
        .st-key-rq_header .vx-rq-name {{
            color: #ffffff;
            font-size: 1.45rem;
            font-weight: 800;
            letter-spacing: 0.05em;
            line-height: 1;
        }}
        .st-key-rq_header .vx-rq-tag {{
            color: #D5E2EE;
            font-size: 0.68rem;
            font-weight: 700;
            letter-spacing: 0.02em;
            line-height: 1.35;
            margin-top: 0.18rem;
        }}
        .vx-rq-stats {{
            display: flex;
            flex-wrap: wrap;
            align-items: center;
            justify-content: center;
            gap: 0.35rem;
        }}
        .vx-rq-pill {{
            display: inline-block;
            background: #FDECEC;
            color: #C81E1E;
            border-radius: 999px;
            padding: 0.38rem 0.7rem;
            font-size: 0.66rem;
            font-weight: 800;
            letter-spacing: 0.02em;
            line-height: 1.35;
        }}
        .vx-rq-demo {{
            display: inline-block;
            background: #E7F0FB;
            color: #145A94;
            border-radius: 999px;
            padding: 0.16rem 0.45rem;
            font-size: 0.62rem;
            font-weight: 800;
            letter-spacing: 0.04em;
        }}
        .vx-rq-person b,
        .vx-rq-person span {{
            display: block;
        }}
        .vx-rq-person b {{
            color: #ffffff;
            font-size: 0.82rem;
        }}
        .vx-rq-person span {{
            color: #D5E2EE;
            font-size: 0.7rem;
        }}
        .st-key-rq_avatar {{
            position: relative;
            width: 46px;
        }}
        .st-key-rq_avatar [data-testid="stImage"] {{
            position: relative;
        }}
        .st-key-rq_avatar [data-testid="stImage"]::after {{
            content: "";
            position: absolute;
            width: 10px;
            height: 10px;
            border-radius: 50%;
            background: #22C55E;
            border: 2px solid #10233F;
            right: 0;
            bottom: 2px;
        }}
        .st-key-rq_header [data-testid="stIconMaterial"],
        .st-key-rq_header .material-symbols-rounded {{
            color: #ffffff;
            font-size: 22px;
        }}
        .vx-rq-clock {{
            display: flex;
            justify-content: flex-end;
            align-items: center;
            gap: 0.4rem;
            color: #5E7388;
            font-size: 0.75rem;
            font-weight: 700;
            margin: 0.35rem 0.15rem 0.45rem;
        }}
        .st-key-rq_tab_all button,
        .st-key-rq_tab_priority button,
        .st-key-rq_tab_awaiting button,
        .st-key-rq_tab_referred button {{
            background: transparent !important;
            color: #5E7388 !important;
            border: none !important;
            border-bottom: 3px solid transparent !important;
            border-radius: 0 !important;
            box-shadow: none !important;
            font-weight: 800 !important;
            font-size: 0.74rem !important;
            min-height: 44px;
            padding: 0.2rem 0.1rem 0.35rem !important;
            white-space: normal !important;
        }}
        .st-key-rq_tab_all button[data-testid="stBaseButton-primary"],
        .st-key-rq_tab_priority button[data-testid="stBaseButton-primary"],
        .st-key-rq_tab_awaiting button[data-testid="stBaseButton-primary"],
        .st-key-rq_tab_referred button[data-testid="stBaseButton-primary"] {{
            color: #10233F !important;
            border-bottom-color: #14B8C8 !important;
        }}
        .st-key-rq_tab_priority button [data-testid="stIconMaterial"],
        .st-key-rq_tab_priority button .material-symbols-rounded {{
            color: #E11D48 !important;
        }}
        .st-key-rq_toolbar [data-testid="stTextInput"] input {{
            border-radius: 10px;
            min-height: 40px;
        }}
        .st-key-rq_toolbar [data-testid="stSelectbox"] label p,
        .st-key-rq_toolbar [data-testid="stSelectbox"] label {{
            color: #5E7388;
            font-size: 0.68rem;
            font-weight: 700;
        }}
        .st-key-rq_refresh button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1px solid #D7E6F0 !important;
            border-radius: 10px !important;
            font-weight: 800 !important;
            font-size: 0.7rem !important;
            min-height: 40px;
            white-space: normal !important;
        }}
        .vx-rq-note,
        .vx-rq-empty {{
            color: #5E7388;
            font-size: 0.75rem;
            margin: 0.2rem 0 0.45rem;
        }}
        .vx-rq-colhead {{
            color: #7B90A4;
            font-size: 0.62rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            line-height: 1.3;
        }}
        .st-key-rq_head {{
            border-bottom: 1px solid #E6EEF5;
            margin-bottom: 0.35rem;
            padding-bottom: 0.25rem;
        }}
        div[class*="st-key-rq_row_"] {{
            border: 1px solid #E3EEF5;
            border-radius: 12px;
            background: #ffffff;
            box-shadow: 0 1px 3px rgba(16, 35, 63, 0.05);
            padding: 0.35rem 0.45rem 0.2rem !important;
            margin-bottom: 0.45rem;
        }}
        .vx-rq-id {{
            color: #10233F;
            font-size: 0.74rem;
            font-weight: 800;
            line-height: 1.3;
        }}
        .vx-rq-meta,
        .vx-rq-complaint,
        .vx-rq-status span {{
            color: #4C6278;
            font-size: 0.7rem;
            line-height: 1.35;
        }}
        .vx-rq-complaint {{
            margin: 0;
        }}
        .vx-rq-status span,
        .vx-rq-flag,
        .vx-rq-vital,
        .vx-rq-check,
        .vx-rq-badge-note {{
            display: block;
        }}
        .vx-rq-flag,
        .vx-rq-vital,
        .vx-rq-check {{
            font-size: 0.68rem;
            line-height: 1.35;
        }}
        .vx-rq-flag.is-ok,
        .vx-rq-vital.is-ok,
        .vx-rq-check {{
            color: #1B8A4A;
        }}
        .vx-rq-flag.is-warn,
        .vx-rq-vital.is-warn {{
            color: #E07A12;
            font-weight: 700;
        }}
        .vx-rq-flag.is-muted,
        .vx-rq-vital.is-muted {{
            color: #3D5166;
        }}
        .vx-rq-check {{
            font-weight: 700;
        }}
        .vx-rq-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.15rem;
            border-radius: 999px;
            padding: 0.18rem 0.45rem;
            font-size: 0.58rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            line-height: 1.2;
        }}
        .vx-rq-badge.is-priority {{
            background: #FDE8EE;
            color: #D2164A;
        }}
        .vx-rq-badge.is-critical {{
            background: #FDECEC;
            color: #C81E1E;
        }}
        .vx-rq-badge.is-high {{
            background: #FFF1E0;
            color: #E07A12;
        }}
        .vx-rq-badge.is-awaiting {{
            background: #E6F7F6;
            color: #0F8F86;
        }}
        .vx-rq-badge.is-referred {{
            background: #E7F0FB;
            color: #2F6FDB;
        }}
        .vx-rq-badge-note {{
            color: #2F6FDB;
            font-size: 0.66rem;
            font-weight: 700;
            margin-top: 0.15rem;
        }}
        .vx-rq-wait {{
            display: inline-flex;
            align-items: center;
            gap: 0.15rem;
            color: #C47A12;
            font-size: 0.7rem;
            font-weight: 700;
        }}
        .st-key-rq_header [data-testid="stHorizontalBlock"],
        .st-key-rq_toolbar [data-testid="stHorizontalBlock"],
        .st-key-rq_head [data-testid="stHorizontalBlock"],
        .st-key-rq_footer [data-testid="stHorizontalBlock"],
        div[class*="st-key-rq_row_"] [data-testid="stHorizontalBlock"] {{
            flex-wrap: nowrap !important;
            align-items: center !important;
        }}
        .st-key-rq_head [data-testid="stHorizontalBlock"],
        div[class*="st-key-rq_row_"] [data-testid="stHorizontalBlock"] {{
            min-width: 1040px;
        }}
        .st-key-kiosk_shell:has(.st-key-rq_header) {{
            overflow-x: auto;
        }}
        .vx-rq-stack .material-symbols-rounded,
        .vx-rq-wait .material-symbols-rounded,
        .vx-rq-badge .material-symbols-rounded {{
            font-family: "Material Symbols Rounded" !important;
            font-weight: normal !important;
            font-style: normal !important;
            font-size: 14px !important;
            line-height: 1 !important;
            letter-spacing: normal !important;
            text-transform: none !important;
            display: inline-block;
            vertical-align: text-bottom;
            font-feature-settings: "liga" !important;
            -webkit-font-feature-settings: "liga" !important;
        }}
        div[class*="st-key-rq_open_"] button {{
            background: #12A8C4 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 999px !important;
            font-size: 0.62rem !important;
            font-weight: 800 !important;
            letter-spacing: 0.02em;
            min-height: 36px;
            white-space: normal !important;
            line-height: 1.25 !important;
        }}
        .vx-rq-showing,
        .vx-rq-sys {{
            color: #5E7388;
            font-size: 0.7rem;
            line-height: 1.4;
            margin: 0;
        }}
        .st-key-rq_footer {{
            border-top: 1px solid #E6EEF5;
            margin-top: 0.35rem;
            padding-top: 0.45rem;
        }}
        .st-key-rq_pager button[data-testid="stBaseButton-primary"] {{
            background: #14B8C8 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            min-height: 34px;
            min-width: 34px;
            font-weight: 800;
        }}
        .st-key-rq_pager button[data-testid="stBaseButton-secondary"] {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1px solid #D7E6F0 !important;
            border-radius: 8px !important;
            min-height: 34px;
            font-weight: 700;
        }}
        .st-key-rq_refresh_foot button,
        .st-key-rq_from_login button {{
            background: #1286C2 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 10px !important;
            font-weight: 800;
        }}
        .st-key-rq_refresh_foot button {{
            background: transparent !important;
            color: #1B8FD0 !important;
            border: none !important;
            box-shadow: none !important;
            min-height: 32px;
            font-weight: 800;
        }}
        .st-key-rq_from_login button {{
            min-height: 48px;
        }}
        .st-key-rs_header {{
            background: #10233F;
            border-radius: 14px 14px 0 0;
            padding: 0.55rem 0.75rem 0.4rem;
        }}
        .st-key-rs_header .vx-rs-name {{
            color: #ffffff;
            font-size: 1.05rem;
            font-weight: 800;
            letter-spacing: 0.04em;
            line-height: 1.1;
        }}
        .st-key-rs_header .vx-rs-name span {{
            font-size: 0.72rem;
            letter-spacing: 0.06em;
        }}
        .st-key-rs_header .vx-rs-tag {{
            color: #D5E2EE;
            font-size: 0.62rem;
            font-weight: 700;
            letter-spacing: 0.03em;
            margin-top: 0.15rem;
        }}
        .vx-rs-person b,
        .vx-rs-person span {{
            display: block;
            text-align: right;
        }}
        .vx-rs-person b {{
            color: #ffffff;
            font-size: 0.78rem;
        }}
        .vx-rs-person span {{
            color: #D5E2EE;
            font-size: 0.66rem;
        }}
        .st-key-rs_avatar {{
            position: relative;
            width: 42px;
        }}
        .st-key-rs_avatar [data-testid="stImage"]::after {{
            content: "";
            position: absolute;
            width: 9px;
            height: 9px;
            border-radius: 50%;
            background: #22C55E;
            border: 2px solid #10233F;
            right: 0;
            bottom: 1px;
        }}
        .st-key-rs_header [data-testid="stIconMaterial"],
        .st-key-rs_header .material-symbols-rounded {{
            color: #ffffff;
            font-size: 20px;
        }}
        .vx-rs-clock {{
            color: #D5E2EE;
            text-align: right;
            font-size: 0.68rem;
            font-weight: 700;
            margin: 0.15rem 0 0;
        }}
        .st-key-rs_header .material-symbols-rounded {{
            font-family: "Material Symbols Rounded" !important;
            font-weight: normal !important;
            font-style: normal !important;
            line-height: 1 !important;
            letter-spacing: normal !important;
            text-transform: none !important;
            font-feature-settings: "liga" !important;
            -webkit-font-feature-settings: "liga" !important;
        }}
        .st-key-rs_nav {{
            background: #0C1C33;
            border-radius: 0 0 10px 10px;
            padding: 0.25rem 0.35rem 0.4rem;
            margin: -0.35rem 0 0.45rem;
        }}
        .st-key-rs_nav button {{
            background: transparent !important;
            color: #D5E2EE !important;
            border: none !important;
            border-radius: 8px !important;
            font-size: 0.68rem !important;
            font-weight: 700 !important;
            min-height: 34px;
            white-space: normal !important;
        }}
        .vx-rs-current {{
            background: #14B8C8;
            color: #ffffff;
            border-radius: 8px;
            text-align: center;
            font-size: 0.68rem;
            font-weight: 800;
            line-height: 1.25;
            padding: 0.4rem 0.3rem;
        }}
        .vx-rs-patient {{
            display: flex;
            justify-content: space-between;
            gap: 0.6rem;
            align-items: center;
            background: #F7FAFC;
            border: 1px solid #E3EEF5;
            border-radius: 10px;
            padding: 0.4rem 0.6rem;
            margin-top: 0.45rem;
        }}
        .vx-rs-patient span {{
            color: #1A3148;
            font-size: 0.68rem;
            font-weight: 700;
        }}
        .vx-rs-patient b {{
            flex: 0 0 auto;
            background: #E5F8EF;
            color: #157A45;
            border-radius: 999px;
            padding: 0.22rem 0.5rem;
            font-size: 0.6rem;
            letter-spacing: 0.02em;
        }}
        .vx-rs-note,
        .vx-rs-caption {{
            color: #5E7388;
            font-size: 0.68rem;
            margin: 0.3rem 0;
        }}
        .st-key-rs_left,
        .st-key-rs_mid,
        .st-key-rs_right {{
            background: #F4F7FA;
            border: 1px solid #E3EEF5;
            border-radius: 12px;
            padding: 0.4rem 0.45rem 0.5rem;
        }}
        .vx-rs-col {{
            color: #10233F;
            font-size: 0.72rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0.1rem 0 0.35rem;
        }}
        .vx-rs-sub {{
            color: #145A94;
            font-size: 0.66rem;
            font-weight: 800;
            letter-spacing: 0.03em;
            margin: 0.45rem 0 0.2rem;
        }}
        .vx-rs-card,
        .vx-rs-turn,
        .vx-rs-lab {{
            background: #ffffff;
            border: 1px solid #E3EEF5;
            border-radius: 10px;
            box-shadow: 0 1px 2px rgba(16, 35, 63, 0.04);
            padding: 0.4rem 0.5rem;
            margin: 0.28rem 0;
        }}
        .vx-rs-card h3,
        .vx-rs-lab h3,
        .vx-rs-turn b {{
            color: #10233F;
            font-size: 0.66rem;
            margin: 0;
        }}
        .vx-rs-card p,
        .vx-rs-turn p,
        .vx-rs-lab p {{
            color: #3D5166;
            font-size: 0.66rem;
            line-height: 1.35;
            margin: 0.12rem 0;
        }}
        .vx-rs-wave {{
            display: flex;
            align-items: flex-end;
            gap: 2px;
            height: 28px;
            margin-top: 0.25rem;
        }}
        .vx-rs-wave i {{
            display: block;
            width: 3px;
            background: #1B8FD0;
            border-radius: 2px;
        }}
        .vx-rs-time {{
            color: #5E7388;
            font-size: 0.66rem;
            font-weight: 700;
            text-align: right;
            margin: 0;
        }}
        .vx-rs-items {{
            list-style: none;
            margin: 0;
            padding: 0;
        }}
        .vx-rs-items li {{
            display: flex;
            align-items: center;
            gap: 0.3rem;
            background: #ffffff;
            border: 1px solid #E6EEF5;
            border-radius: 8px;
            padding: 0.22rem 0.35rem;
            margin: 0.18rem 0;
            font-size: 0.64rem;
        }}
        .vx-rs-items li span {{
            flex: 1;
            color: #1A3148;
        }}
        .vx-rs-items li b {{
            border-radius: 999px;
            padding: 0.08rem 0.35rem;
            font-size: 0.56rem;
            letter-spacing: 0.03em;
        }}
        .vx-rs-items li b.is-confirmed {{
            background: #E5F8EF;
            color: #157A45;
        }}
        .vx-rs-items li b.is-denied {{
            background: #FDECEC;
            color: #C81E1E;
        }}
        .vx-rs-items li b.is-unknown {{
            background: #EEF2F6;
            color: #5E7388;
        }}
        .vx-rs-items li em {{
            color: #1B8FD0;
            font-style: normal;
            font-size: 0.58rem;
            font-weight: 700;
        }}
        .vx-rs-trail {{
            margin: 0.1rem 0 0.2rem;
            padding-left: 1rem;
            color: #3D5166;
            font-size: 0.66rem;
        }}
        .vx-rs-pair {{
            display: grid;
            grid-template-columns: 1.2fr 0.8fr;
            gap: 0.25rem 0.4rem;
            align-items: start;
        }}
        .vx-rs-pair strong {{
            color: #10233F;
            font-size: 0.78rem;
        }}
        .st-key-kiosk_shell:has(.st-key-rs_header) {{
            overflow-x: auto;
        }}
        .st-key-kiosk_shell:has(.st-key-rs_header) [data-testid="stHorizontalBlock"]:has(.st-key-rs_left) {{
            flex-wrap: nowrap !important;
            min-width: 1080px;
            align-items: flex-start !important;
        }}
        .vx-rs-pair strong b,
        .vx-rs-lines i {{
            color: #157A45;
            font-style: normal;
            font-size: 0.6rem;
            font-weight: 800;
        }}
        .vx-rs-raw {{
            font-family: ui-monospace, Consolas, monospace;
            font-size: 0.6rem !important;
        }}
        .vx-rs-valid {{
            color: #8AA0B4 !important;
            font-size: 0.58rem !important;
            font-weight: 800;
            letter-spacing: 0.04em;
        }}
        .vx-rs-audit {{
            display: flex;
            flex-wrap: wrap;
            gap: 0.35rem 0.7rem;
            align-items: center;
            border-top: 1px solid #E6EEF5;
            margin-top: 0.55rem;
            padding-top: 0.45rem;
            color: #5E7388;
            font-size: 0.66rem;
        }}
        .vx-rs-audit p {{
            flex-basis: 100%;
            margin: 0;
        }}
        .st-key-rs_photo button,
        .st-key-rs_notes button {{
            background: #ffffff !important;
            color: #10233F !important;
            border: 1px solid #D7E6F0 !important;
            border-radius: 8px !important;
            font-size: 0.64rem !important;
            font-weight: 800 !important;
            min-height: 36px;
            white-space: normal !important;
        }}
        .st-key-rs_proceed button {{
            background: #12A8C4 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            font-size: 0.64rem !important;
            font-weight: 800 !important;
            min-height: 36px;
            white-space: normal !important;
        }}
        .st-key-rs_play button {{
            background: #10233F !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            min-height: 34px;
            font-size: 0.7rem !important;
            font-weight: 800 !important;
        }}
        </style>
        """
    )
