"""Experiment 6: DFS to explore connected locations in a network."""

network = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
    "G": ["H"],       # G and H are cut off from the rest
    "H": ["G"],
}


def dfs(graph, node, visited, order):
    visited.add(node)
    order.append(node)
    for neighbour in graph[node]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited, order)


start = "A"
visited, order = set(), []
dfs(network, start, visited, order)

print("DFS traversal from", start, ":", " -> ".join(order))
print("Unreachable locations:", sorted(set(network) - visited))

print("\nConnected groups in the network:")
visited, group_number = set(), 0
for location in network:
    if location not in visited:
        group = []
        dfs(network, location, visited, group)
        group_number += 1
        print(f"  Group {group_number}: {group}")
