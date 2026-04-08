"""Tests for sample data integrity."""

from sample_data import get_incidents, get_escalation_rules, get_runbooks


def test_incidents_not_empty():
    incidents = get_incidents()
    assert len(incidents) > 0


def test_incident_structure():
    incidents = get_incidents()
    required_keys = {"id", "severity", "service", "summary", "status"}
    for inc in incidents:
        assert required_keys.issubset(inc.keys())


def test_escalation_rules():
    rules = get_escalation_rules()
    assert len(rules) >= 2
    for rule in rules:
        assert "trigger" in rule and "action" in rule
