from aibrain_uk.brain.intents import Intent
from aibrain_uk.brain.classifier import classify
from aibrain_uk.brain.router import route, think


class TestClassifier:
    def test_calendar_query(self):
        assert classify("what's on my calendar next week") == Intent.CALENDAR_QUERY

    def test_citation_lookup(self):
        assert classify("check this citation [2023] EWCA Civ 123") == Intent.CITATION_LOOKUP

    def test_court_query(self):
        assert classify("which court has jurisdiction for this") == Intent.COURT_QUERY

    def test_compliance_flag_sra(self):
        assert classify("is this publicity allowed under SRA rules") == Intent.COMPLIANCE_FLAG

    def test_compliance_flag_aml(self):
        assert classify("do I need KYC and AML checks for this") == Intent.COMPLIANCE_FLAG

    def test_compliance_flag_uk_gdpr(self):
        assert classify("does UK GDPR apply to this data breach") == Intent.COMPLIANCE_FLAG

    def test_deadline_check(self):
        assert classify("what's the limitation deadline for this") == Intent.DEADLINE_CHECK

    def test_drafting_need(self):
        assert classify("help me draft a skeleton argument") == Intent.DRAFTING_NEED

    def test_matter_update(self):
        assert classify("the matter was filed today") == Intent.MATTER_UPDATE

    def test_calendar_add(self):
        assert classify("add to calendar for next Friday") == Intent.CALENDAR_ADD

    def test_unknown(self):
        assert classify("banana smoothie recipe") == Intent.UNKNOWN


class TestRouter:
    def test_routes_calendar_query_to_calendar_agent(self):
        assert route(Intent.CALENDAR_QUERY) == "calendar_agent"

    def test_routes_citation_to_citation_agent(self):
        assert route(Intent.CITATION_LOOKUP) == "citation_agent"

    def test_routes_court_to_court_agent(self):
        assert route(Intent.COURT_QUERY) == "court_agent"

    def test_routes_compliance_to_compliance_agent(self):
        assert route(Intent.COMPLIANCE_FLAG) == "compliance_agent"

    def test_routes_drafting_to_drafting_agent(self):
        assert route(Intent.DRAFTING_NEED) == "drafting_agent"

    def test_routes_unknown_to_matter_agent(self):
        assert route(Intent.UNKNOWN) == "matter_agent"

    def test_routes_governance_intents_to_dedicated_handlers(self):
        assert route(Intent.RISK_ASSESSMENT) != "matter_agent"
        assert route(Intent.TRANSPARENCY_GATE) != "matter_agent"
        assert route(Intent.DIRECT_ACCESS_CHECK) != "matter_agent"
        assert route(Intent.AUDIT_QUERY) != "matter_agent"


class TestGovernanceRouting:
    def test_risk_assessment_invokes_core_matrix(self, monkeypatch, tmp_path):
        monkeypatch.setenv("HOME", str(tmp_path))
        monkeypatch.setenv("USERPROFILE", str(tmp_path))
        monkeypatch.setattr("aibrain_uk.brain.specialists.answer", lambda *a, **k: None)

        resp = think("run a risk assessment on this matter")
        assert resp["ok"] is True
        assert resp["intent"] == "risk_assessment"
        assert resp["result"]["overall_risk"] in ("low", "medium", "high")

    def test_transparency_gate_invokes_core_gate(self, monkeypatch):
        monkeypatch.setattr("aibrain_uk.brain.specialists.answer", lambda *a, **k: None)

        resp = think("transparency check before client disclosure")
        assert resp["ok"] is True
        assert resp["intent"] == "transparency_gate"
        assert resp["result"]["rule"] == "rC19"
        assert "rC19" in resp["result"]["prompt"]

    def test_direct_access_check_invokes_core_gate(self, monkeypatch):
        monkeypatch.setattr("aibrain_uk.brain.specialists.answer", lambda *a, **k: None)

        resp = think("public access lay client check for M-001")
        assert resp["ok"] is True
        assert resp["intent"] == "direct_access_check"
        assert resp["result"]["rule"] == "rC123"
        assert "rC123" in resp["result"]["prompt"]

    def test_audit_query_invokes_core_audit_log(self, monkeypatch, tmp_path):
        monkeypatch.setenv("HOME", str(tmp_path))
        monkeypatch.setenv("USERPROFILE", str(tmp_path))
        monkeypatch.setattr("aibrain_uk.brain.specialists.answer", lambda *a, **k: None)

        resp = think("show audit log entries")
        assert resp["ok"] is True
        assert resp["intent"] == "audit_query"
        assert resp["result"]["rule"] == "rC87.2"
        assert isinstance(resp["result"]["entries"], list)
