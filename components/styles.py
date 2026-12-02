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
        </style>
        """
    )
