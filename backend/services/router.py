def assign_queue(category: str, urgency: str) -> str:
    if urgency == "critical":
        return "escalation_team"
    if urgency == "high":
        return {
            "hardware": "hardware_priority",
            "software": "software_priority",
            "network": "network_priority",
            "access": "access_team",
        }.get(category, "it_support_priority")
    if category == "hardware":
        return "hardware_standard"
    if category == "software":
        return "software_standard"
    if category == "network":
        return "network_standard"
    if category == "access":
        return "access_team"
    return "it_support_general"
