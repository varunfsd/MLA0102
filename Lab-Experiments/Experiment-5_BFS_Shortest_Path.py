"""Experiment 5: BFS for the shortest path in an unweighted city road network."""
from collections import deque

road_network = {
    "Home": ["Market", "School"],
    "Market": ["Home", "Hospital", "Park"],
    "School": ["Home", "Park"],
    "Hospital": ["Market", "Station"],
    "Park": ["Market", "School", "Mall"],
    "Station": ["Hospital", "Airport"],
    "Mall": ["Park", "Airport"],
    "Airport": ["Station", "Mall"],
}


def bfs_shortest_path(graph, start, goal):
    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        node = path[-1]
        if node == goal:
            return path
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])
    return None


start, goal = "Home", "Airport"
path = bfs_shortest_path(road_network, start, goal)

if path:
    print("Shortest path:", " -> ".join(path))
    print("Number of roads travelled:", len(path) - 1)
else:
    print(f"No path from {start} to {goal}.")
