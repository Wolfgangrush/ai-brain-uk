"""BSB rC19 transparency gate agent — wraps core/gates.py."""

from __future__ import annotations

from aibrain_uk.core.gates import TRANSPARENCY_PROMPT, transparency_gate


def handle(payload: str) -> dict:
    """Invoke the BSB rC19 client transparency disclosure gate."""
    result = transparency_gate(artifact_description=(payload or "").strip())
    return {
        "agent": "transparency_agent",
        "status": "ok",
        "rule": "rC19",
        "prompt": TRANSPARENCY_PROMPT,
        "response": result.response.value,
        "artifact_description": result.artifact_description,
        "timestamp": result.timestamp,
    }
