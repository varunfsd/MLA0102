"""Experiment 7: Search agent for a partially observable environment.

Two-room vacuum world. The agent does not know the complete state, so it searches
over BELIEF STATES (the set of all states it might be in).
A physical state is (location, dirt_in_room_A, dirt_in_room_B).
"""
from collections import deque
from itertools import product

ACTIONS = ["Left", "Right", "Suck"]
ALL_STATES = frozenset(product(["A", "B"], [True, False], [True, False]))


def result(state, action):
    location, dirt_a, dirt_b = state
    if action == "Left":
        return ("A", dirt_a, dirt_b)
    if action == "Right":
        return ("B", dirt_a, dirt_b)
    if location == "A":
        return (location, False, dirt_b)
    return (location, dirt_a, False)


def predict(belief, action):
    return frozenset(result(state, action) for state in belief)


def is_goal(belief):
    """The goal is reached only if every possible state is clean."""
    return all(not dirt_a and not dirt_b for _, dirt_a, dirt_b in belief)


def belief_search(initial_belief):
    queue = deque([(initial_belief, [])])
    visited = {initial_belief}

    while queue:
        belief, plan = queue.popleft()
        if is_goal(belief):
            return plan
        for action in ACTIONS:
            next_belief = predict(belief, action)
            if next_belief not in visited:
                visited.add(next_belief)
                queue.append((next_belief, plan + [action]))
    return None


def run(title, initial_belief):
    print(f"\n{title}")
    print("Possible states at the start:", len(initial_belief))
    plan = belief_search(initial_belief)
    print("Plan:", plan)

    belief = initial_belief
    for action in plan:
        belief = predict(belief, action)
        print(f"  After {action:<5}: {len(belief)} possible state(s)")
    print("All rooms are guaranteed to be clean.")


run("Case 1: No sensors (location and dirt unknown)", ALL_STATES)

run("Case 2: Location sensor only (agent knows it is in room A)",
    frozenset(s for s in ALL_STATES if s[0] == "A"))
