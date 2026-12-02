"""BSB rC123 direct access check agent — wraps core/gates.py."""

from __future__ import annotations

from aibrain_uk.core.gates import R123_PROMPT, direct_access_check


def handle(payload: str) -> dict:
    """Invoke the BSB rC123 Public Access / Direct Access AI reliance check."""
    result = direct_access_check(matter_id=(payload or "").strip())
    return {
        "agent": "direct_access_agent",
        "status": "ok",
        "rule": "rC123",
        "prompt": R123_PROMPT,
        "confirmed": result.confirmed,
        "matter_id": result.matter_id,
        "timestamp": result.timestamp,
    }
