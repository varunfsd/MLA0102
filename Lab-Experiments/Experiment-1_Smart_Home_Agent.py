"""Experiment 1: Intelligent agent for a smart home (simple reflex agent)."""


def smart_home_agent(percept):
    """Return a list of actions based on the current percept."""
    actions = []

    # Safety rules have the highest priority
    if percept["smoke"]:
        return ["Sound the fire alarm", "Turn off gas and appliances",
                "Unlock the doors", "Notify the owner"]

    if not percept["occupied"]:
        actions += ["Turn off lights", "Turn off AC and fan", "Lock the doors"]
        if percept["motion"]:
            actions.append("Send intruder alert")
        return actions

    if percept["temperature"] > 30:
        actions.append("Turn on AC")
    elif percept["temperature"] > 25:
        actions.append("Turn on fan")
    else:
        actions.append("Turn off AC and fan")

    if percept["light_level"] < 40:
        actions.append("Turn on lights")
    else:
        actions.append("Turn off lights")

    return actions


environment = [
    {"temperature": 33, "light_level": 20, "occupied": True, "motion": True, "smoke": False},
    {"temperature": 27, "light_level": 80, "occupied": True, "motion": True, "smoke": False},
    {"temperature": 29, "light_level": 30, "occupied": False, "motion": False, "smoke": False},
    {"temperature": 24, "light_level": 50, "occupied": False, "motion": True, "smoke": False},
    {"temperature": 40, "light_level": 60, "occupied": True, "motion": True, "smoke": True},
]

for number, percept in enumerate(environment, start=1):
    print(f"\nSituation {number}: {percept}")
    print("Actions:")
    for action in smart_home_agent(percept):
        print("  -", action)
