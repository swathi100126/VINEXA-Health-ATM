"""Read whether a Groq key is stored on this computer.

This file is the backend. It never sends a checkup, and it never
returns the key itself.
"""

from __future__ import annotations

import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

MISSING_MESSAGE = (
    "Groq key is not set. Copy .streamlit/secrets.toml.example to "
    ".streamlit/secrets.toml, paste your GROQ_API_KEY, save the file, "
    "and restart the app."
)
READY_MESSAGE = (
    "Groq key found in .streamlit/secrets.toml. "
    "This welcome screen does not send any checkup to Groq."
)


def groq_key_status() -> dict[str, bool | str]:
    """Say if GROQ_API_KEY is present. The key value stays hidden."""
    configured = False
    try:
        value = st.secrets["GROQ_API_KEY"]
        configured = bool(str(value).strip())
    except (KeyError, FileNotFoundError, StreamlitSecretNotFoundError):
        configured = False
    except Exception:
        configured = False

    return {
        "configured": configured,
        "message": READY_MESSAGE if configured else MISSING_MESSAGE,
    }
