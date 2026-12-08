# Implementation of Hill Climbing

def hill_climbing(graph, h, start, goal):
    """
    Hill Climbing - Beam Search with l = 1.
    From the current node we move only to its best child (by h). There is no going back.
    If no child is better than the current node - we are stuck (local maximum).

    """

    current = start
    path = [start]
    cost = 0

    while current != goal:
        children = graph[current]

        # No children - dead end:
        if not children:
            return None, None

        # 1) Find the best child (the one with the smallest h):
        best_child, best_edge_cost = min(children, key=lambda x: h[x[0]])

        # 2) If it is not better than the current node - we are stuck:
        if h[best_child] >= h[current]:
            return None, None

        # 3) Otherwise move to it:
        current = best_child
        path.append(current)
        cost += best_edge_cost

    return path, cost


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
    path, cost = hill_climbing(graph, h, "S", "G")

    if path is None:
        print("Stuck - no better neighbour")
    else:
        print("Path:", " -> ".join(path))
        print("Cost:", cost)


if __name__ == "__main__":
    main()
