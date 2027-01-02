"""Experiment 10: A* Search for an optimal route.
f(n) = g(n) + h(n), where g is the actual path cost and h is the heuristic distance."""
import heapq

# Road map of Romania (distances in km)
roads = [
    ("Arad", "Zerind", 75), ("Arad", "Sibiu", 140), ("Arad", "Timisoara", 118),
    ("Zerind", "Oradea", 71), ("Oradea", "Sibiu", 151), ("Timisoara", "Lugoj", 111),
    ("Lugoj", "Mehadia", 70), ("Mehadia", "Drobeta", 75), ("Drobeta", "Craiova", 120),
    ("Craiova", "Rimnicu", 146), ("Craiova", "Pitesti", 138), ("Sibiu", "Fagaras", 99),
    ("Sibiu", "Rimnicu", 80), ("Rimnicu", "Pitesti", 97), ("Fagaras", "Bucharest", 211),
    ("Pitesti", "Bucharest", 101),
]

graph = {}
for city_a, city_b, distance in roads:
    graph.setdefault(city_a, {})[city_b] = distance
    graph.setdefault(city_b, {})[city_a] = distance
# Estimated straight-line distance from each city to Bucharest
heuristic = {
    "Arad": 366, "Zerind": 374, "Oradea": 380, "Sibiu": 253, "Timisoara": 329,
    "Lugoj": 244, "Mehadia": 241, "Drobeta": 242, "Craiova": 160, "Rimnicu": 193,
    "Fagaras": 176, "Pitesti": 100, "Bucharest": 0,
}


def a_star_search(start, goal):
    frontier = [(heuristic[start], 0, start, [start])]
    best_cost = {start: 0}

    while frontier:
        f, g, city, path = heapq.heappop(frontier)
        if city == goal:
            return path, g
        if g > best_cost[city]:
            continue  # a cheaper way to this city was already found
        print(f"Expanding {city:<10} g={g:<4} h={heuristic[city]:<4} f={f}")
        for neighbour, distance in graph[city].items():
            new_g = g + distance
            if new_g < best_cost.get(neighbour, float("inf")):
                best_cost[neighbour] = new_g
                heapq.heappush(frontier, (new_g + heuristic[neighbour], new_g,
                                          neighbour, path + [neighbour]))
    return None, None


# The heuristic values above are only valid for the destination Bucharest
path, cost = a_star_search("Arad", "Bucharest")
if path:
    print("\nOptimal route:", " -> ".join(path))
    print("Total cost:", cost, "km")
else:
    print("No route found.")
