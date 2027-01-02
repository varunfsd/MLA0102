"""Experiment 2: Water distribution using the Water Jug Problem (state-space search with BFS)."""
from collections import deque


def successors(x, y, cap_x, cap_y):
    """Generate all states reachable from (x, y)."""
    pour_xy = min(x, cap_y - y)
    pour_yx = min(y, cap_x - x)
    return [
        ((cap_x, y), "Fill Jug A"),
        ((x, cap_y), "Fill Jug B"),
        ((0, y), "Empty Jug A"),
        ((x, 0), "Empty Jug B"),
        ((x - pour_xy, y + pour_xy), "Pour Jug A into Jug B"),
        ((x + pour_yx, y - pour_yx), "Pour Jug B into Jug A"),
    ]


def solve(cap_x, cap_y, target):
    start = (0, 0)
    queue = deque([(start, [("Start", start)])])
    visited = {start}

    while queue:
        (x, y), path = queue.popleft()
        if x == target or y == target:
            return path
        for state, action in successors(x, y, cap_x, cap_y):
            if state not in visited:
                visited.add(state)
                queue.append((state, path + [(action, state)]))
    return None


capacity_a, capacity_b, target = 4, 3, 2
print(f"Jug A = {capacity_a} L, Jug B = {capacity_b} L, Target = {target} L\n")

solution = solve(capacity_a, capacity_b, target)
if solution:
    for step, (action, state) in enumerate(solution):
        print(f"Step {step}: {action:<24} -> (A={state[0]}, B={state[1]})")
else:
    print("No solution exists.")
