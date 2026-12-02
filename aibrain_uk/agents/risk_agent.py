"""BSB 3x3 risk assessment agent — wraps core/risk_assessment.py."""

from __future__ import annotations

from aibrain_uk.core.risk_assessment import classify_session


def handle(payload: str) -> dict:
    """Classify session risk across BSB application, use, and technology axes."""
    classification = classify_session(payload or "")
    return {
        "agent": "risk_agent",
        "status": "ok",
        **classification.to_dict(),
    }
