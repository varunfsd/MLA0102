"""Experiment 8: Uniform Cost Search for the minimum-cost route between two cities."""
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


def uniform_cost_search(start, goal):
    frontier = [(0, start, [start])]
    explored = set()

    while frontier:
        cost, city, path = heapq.heappop(frontier)
        if city == goal:
            return path, cost
        if city in explored:
            continue
        explored.add(city)
        for neighbour, distance in graph[city].items():
            if neighbour not in explored:
                heapq.heappush(frontier, (cost + distance, neighbour, path + [neighbour]))
    return None, None


path, cost = uniform_cost_search("Arad", "Bucharest")
if path:
    print("Minimum-cost route:", " -> ".join(path))
    print("Total cost:", cost, "km")
else:
    print("No route found.")
