"""
proSapient — IT Desktop Support Engineer POC
Incident Response & Escalation Engine

Demonstrates production support capabilities: incident classification,
automated escalation, runbook execution, and post-incident analysis.
"""

from sample_data import get_incidents, get_escalation_rules, get_runbooks


def classify_incident(incident):
    """Classify incident severity and determine escalation path."""
    severity_map = {"critical": 1, "high": 2, "medium": 3, "low": 4}
    severity = severity_map.get(incident.get("severity", "medium"), 3)
    needs_escalation = severity <= 2 or incident.get("customer_impact", False)
    return {
        "incident_id": incident["id"],
        "severity_level": severity,
        "needs_escalation": needs_escalation,
        "escalation_path": "L2 → L3 → On-Call Manager" if needs_escalation else "L1 Resolution",
    }


def run_diagnostics():
    """Run incident diagnostics dashboard."""
    incidents = get_incidents()
    rules = get_escalation_rules()
    runbooks = get_runbooks()

    print("=" * 60)
    print(f"  proSapient — Incident Response Dashboard")
    print("=" * 60)

    print(f"\n--- Active Incidents ({len(incidents)}) ---")
    for inc in incidents:
        result = classify_incident(inc)
        esc = "ESCALATE" if result["needs_escalation"] else "L1"
        print(f"  [{inc['id']}] {inc['severity'].upper()} | {inc['service']} | {esc} | {inc['summary']}")

    print(f"\n--- Escalation Rules ({len(rules)}) ---")
    for rule in rules:
        print(f"  {rule['trigger']} → {rule['action']}")

    print(f"\n--- Available Runbooks ({len(runbooks)}) ---")
    for rb in runbooks:
        print(f"  [{rb['id']}] {rb['name']} ({rb['category']})")

    return {"incidents": incidents, "rules": rules, "runbooks": runbooks}


if __name__ == "__main__":
    run_diagnostics()
