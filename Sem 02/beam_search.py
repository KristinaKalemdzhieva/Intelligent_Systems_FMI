# Implementation of Beam Search

def beam_search(graph, h, start, goal, beam_width):
    """
    Beam Search - Greedy search with a limited queue.
    After every step we keep only the beam_width best nodes (by h)
    and remove all the others forever - we never come back to them.

    """

    # 1) Put the start node in the queue:
    # each element is (node, path to the node, cost of the path)
    queue = [(start, [start], 0)]
    expanded = []

    while queue:
        # 2) Pop the best node (the queue is always sorted by h):
        node, path, cost = queue.pop(0)
        expanded.append(node)

        # 3) If it is the goal - we found a solution:
        if node == goal:
            return path, cost, expanded

        # 4) Add its children:
        for child, edge_cost in graph[node]:
            queue.append((child, path + [child], cost + edge_cost))

        # 5) Sort by h and keep only the best beam_width nodes:
        # (sort is stable - on equal h the node that was added earlier stays first)
        queue.sort(key=lambda x: h[x[0]])
        queue = queue[:beam_width]

    return None, None, expanded


def main():
    # The graph from the README: node -> [(child, edge cost), ...] and the heuristic h(n)
    graph = {
        "S": [("A", 4), ("B", 10), ("C", 11)],
        "A": [("B", 8), ("D", 5)],
        "B": [("D", 15)],
        "C": [("D", 8), ("F", 2), ("E", 20)],
        "D": [("H", 16), ("I", 20), ("F", 1)],
        "E": [("G", 19)],
        "F": [("G", 13)],
        "H": [("I", 1), ("J", 2)],
        "I": [("J", 5), ("K", 13), ("G", 5)],
        "J": [("K", 7)],
        "K": [("G", 16)],
        "G": [],
    }
    h = {"S": 7, "A": 8, "B": 6, "C": 5, "D": 5, "E": 3, "F": 3, "H": 7, "I": 4, "J": 5, "K": 3, "G": 0}
    beam_width = 2

    path, cost, expanded = beam_search(graph, h, "S", "G", beam_width)

    print(f"l = {beam_width}")
    print("Order of popped nodes:", " ".join(expanded))

    if path is None:
        print("The goal was removed from the beam - no solution found")
    else:
        print("Path:", " -> ".join(path))
        print("Cost:", cost)


if __name__ == "__main__":
    main()
