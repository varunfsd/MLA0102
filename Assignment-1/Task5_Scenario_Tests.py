"""
MLA01 - Assignment 1, Task 5: scenario tests for the hospital delivery agent

Run:   python Task5_Scenario_Tests.py
Needs: Python 3.8 or later (no external libraries)
Note:  this is a simulation; map times, events and deadlines are assumed.
"""

import heapq

# Travel time in seconds; paths work both ways. W is a ward.
MAP = {
    ("P", "A"): 20, ("P", "B"): 30, ("A", "B"): 15, ("A", "L1"): 20,
    ("B", "L2"): 25, ("B", "W"): 20, ("L1", "ICU"): 40, ("L2", "ICU"): 45,
}
H_ICU = {"P": 70, "A": 55, "B": 60, "W": 80, "L1": 40, "L2": 45, "ICU": 0}


def edge(a, b):
    return frozenset((a, b))


def cost_of(a, b):
    return MAP.get((a, b)) or MAP[(b, a)]


def a_star(start, goal, blocked):
    """Cheapest open path. For goals other than the ICU, h = 0."""
    h = H_ICU if goal == "ICU" else {}
    frontier = [(h.get(start, 0), 0, start, [])]
    best = {start: 0}
    while frontier:
        _, g, node, path = heapq.heappop(frontier)
        if node == goal:
            return path, g
        for (a, b), c in MAP.items():
            if edge(a, b) in blocked or node not in (a, b):
                continue
            nxt = b if node == a else a
            if g + c < best.get(nxt, float("inf")):
                best[nxt] = g + c
                heapq.heappush(frontier, (g + c + h.get(nxt, 0), g + c,
                                          nxt, path + [nxt]))
    return None, None


def request(item, dest, at, deadline, urgent=False, loaded=True):
    return dict(item=item, dest=dest, at=at, deadline=deadline,
                urgent=urgent, loaded=loaded, done=None)


def run(title, requests, blockages=None, stops=None,
        replan=True, priority=True):
    blockages, stops = blockages or {}, dict(stops or {})
    node, t, blocked, plan, goal, searches = "P", 0, set(), [], None, 0
    print(f"\n=== {title} ===")

    def log(text):
        print(f"  t={t:>3}s  {text}")

    while any(r["done"] is None for r in requests):
        blocked |= {edge(*e) for e in blockages.get(node, [])}

        if stops.get(node, 0) > 0:  # safety rule comes first
            log(f"STOP at {node}: person in front")
            stops[node] -= 5
            t += 5
            continue

        active = [r for r in requests if r["at"] <= t and r["done"] is None]
        if priority:  # urgent first, then earliest deadline
            active.sort(key=lambda r: (not r["urgent"], r["deadline"]))
        job = active[0]

        if not job["loaded"] and node == "P":
            job["loaded"] = True
            log(f"Pick up {job['item']}")
            continue
        if job["loaded"] and node == job["dest"]:
            job["done"] = t
            log(f"Deliver {job['item']} at {node}")
            continue

        target = job["dest"] if job["loaded"] else "P"
        stale = replan and any(edge(*s) in blocked
                               for s in zip([node] + plan, plan))
        if target != goal or not plan or stale:
            path, cost = a_star(node, target, blocked)
            searches += 1
            if path is None:
                log("No safe path: ALERT STAFF")
                break
            plan, goal = path, target
            log(f"Plan: {' > '.join([node] + path)} (cost {cost}s)")

        nxt = plan[0]
        if edge(node, nxt) in blocked:
            log(f"STOP: {node}-{nxt} is blocked and the plan is fixed")
            break
        plan.pop(0)
        t += cost_of(node, nxt)
        log(f"Move {node} > {nxt}")
        node = nxt

    print("  Results:")
    for r in requests:
        if r["done"] is None:
            print(f"    {r['item']}: NOT delivered")
        else:
            verdict = "on time" if r["done"] <= r["deadline"] else "LATE"
            print(f"    {r['item']}: {r['done']}s "
                  f"(deadline {r['deadline']}s, {verdict})")
    print(f"    elapsed {t}s | battery used {t / 10:.1f}% "
          f"| searches {searches}")


def routine():
    return [request("medicine", "ICU", 0, 150)]


def with_urgent():
    return [request("ward medicine", "W", 0, 300),
            request("emergency drug", "ICU", 30, 150,
                    urgent=True, loaded=False)]


if __name__ == "__main__":
    obstacle = dict(blockages={"A": [("A", "L1")]}, stops={"B": 10})

    run("TC1 Normal operation", routine())
    run("TC2 Unexpected obstacle", routine(), **obstacle)
    run("TC3 Urgent delivery", with_urgent())
    run("TC4 Failure case: both lift routes blocked", routine(),
        blockages={"A": [("A", "L1"), ("B", "L2")]})
    run("Comparison: TC2 without replanning", routine(),
        replan=False, **obstacle)
    run("Comparison: TC3 without urgency priority", with_urgent(),
        priority=False)
