"""Experiment 3: Monkey and Banana Problem solved with state-space search (BFS)."""
from collections import deque

POSITIONS = ["door", "window", "middle"]
BANANA_POSITION = "middle"


def successors(state):
    """State = (monkey_position, box_position, monkey_on_box, has_banana)."""
    monkey, box, on_box, has_banana = state
    moves = []

    if not on_box:
        for place in POSITIONS:
            if place != monkey:
                moves.append((f"Walk from {monkey} to {place}",
                              (place, box, False, has_banana)))
                if monkey == box:
                    moves.append((f"Push box from {monkey} to {place}",
                                  (place, place, False, has_banana)))
        if monkey == box:
            moves.append(("Climb onto the box", (monkey, box, True, has_banana)))
    else:
        moves.append(("Climb down from the box", (monkey, box, False, has_banana)))
        if box == BANANA_POSITION and not has_banana:
            moves.append(("Grab the bananas", (monkey, box, True, True)))

    return moves


def solve(start):
    queue = deque([(start, [])])
    visited = {start}

    while queue:
        state, plan = queue.popleft()
        if state[3]:  # monkey has the banana
            return plan
        for action, next_state in successors(state):
            if next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, plan + [action]))
    return None


initial_state = ("door", "window", False, False)
print("Monkey is at the door, box is at the window, bananas hang in the middle.\n")

plan = solve(initial_state)
if plan:
    for step, action in enumerate(plan, start=1):
        print(f"Step {step}: {action}")
else:
    print("The monkey cannot get the bananas.")
