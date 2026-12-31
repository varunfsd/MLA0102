import heapq

# Travel time in seconds. Every path works in both directions.
# L1 and L2 are the two lifts. Crowd penalty is taken as 0.
MAP = {
    ("P", "A"): 20, ("P", "B"): 30, ("A", "B"): 15,
    ("A", "L1"): 20, ("B", "L2"): 25,
    ("L1", "ICU"): 40, ("L2", "ICU"): 45,
}

# Heuristic: estimated minimum time from each place to the ICU
H = {"P": 70, "A": 55, "B": 60, "L1": 40, "L2": 45, "ICU": 0}

DEADLINE = 150  # seconds


def edge(a, b):
    """A path between two places, ignoring direction."""
    return frozenset((a, b))


def travel_time(a, b):
    return MAP.get((a, b)) or MAP[(b, a)]


def neighbours(node, blocked):
    """Transition model: places reachable from node by an open path."""
    for (a, b), cost in MAP.items():
        if edge(a, b) in blocked:
            continue
        if a == node:
            yield b, cost
        elif b == node:
            yield a, cost


def a_star(start, goal, blocked):
    """Return (path, cost), or (None, None) if the goal cannot be reached."""
    frontier = [(H[start], 0, start, [])]  # (f, g, node, path)
    best_g = {start: 0}
    step = 0
    print(f"    {'Step':<6}{'Expanded':<10}{'g':<5}{'f':<5}Added to frontier")

    while frontier:
        f, g, node, path = heapq.heappop(frontier)
        if g > best_g[node]:
            continue  # a cheaper route to this node was already found
        step += 1
        row = f"    {step:<6}{node:<10}{g:<5}{f:<5}"

        if node == goal:  # goal test
            print(row + "Goal reached")
            return path, g

        added = []
        for nxt, cost in neighbours(node, blocked):
            new_g = g + cost
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                new_f = new_g + H[nxt]
                heapq.heappush(frontier, (new_f, new_g, nxt, path + [nxt]))
                added.append((new_f, nxt))
        print(row + ", ".join(f"{n} (f={v})" for v, n in sorted(added)))

    return None, None


class DeliveryAgent:
    def __init__(self):
        # State: (location, payload, battery, time) plus known blocked paths
        self.location = "P"
        self.payload = "medicine"
        self.battery = 90.0
        self.time = 0
        self.blocked = set()
        self.plan = []
        self.goal = None

    def update_state(self, percept):
        self.battery -= (percept["time"] - self.time) / 10  # 1% per 10 s
        self.time = percept["time"]
        self.location = percept["location"]
        self.payload = percept["payload"]
        self.blocked = {edge(a, b) for a, b in percept["blocked"]}

    def formulate_goal(self):
        return "ICU" if self.payload else None

    def plan_is_blocked(self):
        here = self.location
        for action in self.plan:
            if action[0] == "Move":
                if edge(here, action[1]) in self.blocked:
                    return True
                here = action[1]
        return False

    def choose_action(self, percept):
        """Select an action, revising the plan if necessary."""
        self.update_state(percept)

        if percept["obstacle_close"]:
            return ("Stop",)

        goal = self.formulate_goal()
        if goal is None:
            return ("Wait",)

        blocked = self.plan_is_blocked()
        if not self.plan or goal != self.goal or blocked:
            reason = "planned path is blocked" if blocked else "new goal"
            print(f"\n  Searching from {self.location} ({reason})")
            path, cost = a_star(self.location, goal, self.blocked)
            if path is None:
                self.plan = []
                return ("Alert staff",)
            self.goal = goal
            self.plan = [("Move", node) for node in path] + [("Deliver",)]
            route = " -> ".join([self.location] + path)
            print(f"  Plan: {route}  (cost {cost} s)\n")

        return self.plan.pop(0)


def simulate():
    """A small environment: corridor A-L1 is found blocked on reaching A."""
    agent = DeliveryAgent()
    location, time, payload = "P", 0, "medicine"
    blocked = []

    while payload:
        if location == "A" and not blocked:
            blocked = [("A", "L1")]
            print("\n  SENSOR: corridor A-L1 is blocked")

        percept = {"location": location, "time": time, "payload": payload,
                   "blocked": blocked, "obstacle_close": False}
        action = agent.choose_action(percept)

        if action[0] == "Move":
            target = action[1]
            time += travel_time(location, target)
            print(f"  t = {time:>3} s   Move {location} -> {target}")
            location = target
        elif action[0] == "Deliver":
            payload = None
            print(f"  t = {time:>3} s   Deliver medicine at {location}")
        else:
            print(f"  t = {time:>3} s   {action[0]}")
            break

    status = "DELIVERED" if payload is None else "NOT DELIVERED"
    on_time = "yes" if payload is None and time <= DEADLINE else "no"
    print(f"\n  Result: {status} | time {time} s | on time: {on_time} "
          f"| battery {agent.battery:.1f}%")


if __name__ == "__main__":
    simulate()
