"""Experiment 4: Recursive solution for the Towers of Hanoi.
Rules: move one disk at a time, and never place a larger disk on a smaller one."""


def hanoi(n, source, auxiliary, destination, towers, counter):
    if n == 0:
        return
    hanoi(n - 1, source, destination, auxiliary, towers, counter)

    disk = towers[source].pop()
    towers[destination].append(disk)
    counter[0] += 1
    print(f"Move {counter[0]}: disk {disk} from {source} to {destination}   {towers}")

    hanoi(n - 1, auxiliary, source, destination, towers, counter)


number_of_disks = 3
towers = {"A": list(range(number_of_disks, 0, -1)), "B": [], "C": []}
counter = [0]

print("Initial state:", towers, "\n")
hanoi(number_of_disks, "A", "B", "C", towers, counter)
print(f"\nSolved in {counter[0]} moves (minimum = {2 ** number_of_disks - 1}).")
