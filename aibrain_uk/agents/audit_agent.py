"""BSB rC87.2 audit query agent — wraps core/audit_log.py."""

from __future__ import annotations

from aibrain_uk.core.audit_log import AuditLogger


def handle(payload: str) -> dict:
    """Query AI audit logs and return retention status."""
    logger = AuditLogger()
    entries = logger.query()
    status = logger.retention_status()
    return {
        "agent": "audit_agent",
        "status": "ok",
        "rule": "rC87.2",
        "query": (payload or "").strip(),
        "entries": entries,
        "total_entries": status["total_entries"],
        "retention_days": status["retention_days"],
        "log_dir": status["log_dir"],
    }
