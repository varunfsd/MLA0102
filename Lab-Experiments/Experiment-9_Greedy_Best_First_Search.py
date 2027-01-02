"""Experiment 9: Greedy Best-First Search using estimated distances.
It always expands the city that looks closest to the goal, so the route may not be optimal."""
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


def greedy_best_first_search(start, goal):
    frontier = [(heuristic[start], start, [start])]
    visited = set()

    while frontier:
        _, city, path = heapq.heappop(frontier)
        if city == goal:
            return path
        if city in visited:
            continue
        visited.add(city)
        for neighbour in graph[city]:
            if neighbour not in visited:
                heapq.heappush(frontier, (heuristic[neighbour], neighbour, path + [neighbour]))
    return None


# The heuristic values above are only valid for the destination Bucharest
path = greedy_best_first_search("Arad", "Bucharest")
if path:
    print("Route found:", " -> ".join(path))
    print("Total distance:", sum(graph[a][b] for a, b in zip(path, path[1:])), "km")
else:
    print("No route found.")
