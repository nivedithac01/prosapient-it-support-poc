"""
Sample data for proSapient Incident Response POC.
"""


def get_incidents():
    return [
        {"id": "INC-5001", "severity": "critical", "service": "Trading Platform", "summary": "Order execution latency > 500ms", "customer_impact": True, "status": "Open"},
        {"id": "INC-5002", "severity": "high", "service": "Authentication", "summary": "SSO intermittent failures — EMEA region", "customer_impact": True, "status": "In Progress"},
        {"id": "INC-5003", "severity": "medium", "service": "Email", "summary": "Exchange Online delayed delivery > 15 min", "customer_impact": False, "status": "Open"},
        {"id": "INC-5004", "severity": "low", "service": "Printing", "summary": "Floor 3 printer offline", "customer_impact": False, "status": "Open"},
    ]


def get_escalation_rules():
    return [
        {"trigger": "P1 no response in 5 min", "action": "Page on-call L2 engineer"},
        {"trigger": "P1 unresolved in 30 min", "action": "Escalate to L3 + notify manager"},
        {"trigger": "P2 no response in 15 min", "action": "Auto-assign to available L2"},
        {"trigger": "Customer-impacting incident", "action": "Notify stakeholder comms channel"},
    ]


def get_runbooks():
    return [
        {"id": "RB-001", "name": "Trading Platform Latency", "category": "Production Support"},
        {"id": "RB-002", "name": "SSO/Authentication Failure", "category": "Identity & Access"},
        {"id": "RB-003", "name": "Network Connectivity Loss", "category": "Infrastructure"},
    ]
