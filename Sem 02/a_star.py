# Implementation of A* search (tree search)

import heapq


def a_star(graph, h, start, goal):
    """
    A* search - the priority queue is ordered by f(n) = g(n) + h(n), where:
        -> g(n) is the cost of the path from the start to n (what we have already paid)
        -> h(n) is the estimate from n to the goal
    The goal test is done when a node is popped from the frontier, not when it is added.
    This is tree search - a node can be expanded more than once (through different paths).

    """

    # The counter breaks ties: on equal f the node that was added earlier is popped first
    counter = 0

    # 1) Put the start node in the frontier:
    # each element is (f, counter, node, path to the node, g)
    priority_queue = [(h[start], counter, start, [start], 0)]
    expanded = []

    while priority_queue:
        # 2) Pop the node with the smallest f:
        f, _, node, path, g = heapq.heappop(priority_queue)
        expanded.append(f"{node}(f={f})")

        # 3) If it is the goal - we found a solution:
        if node == goal:
            return path, g, expanded

        # 4) Otherwise add its children with f = g + h:
        for child, edge_cost in graph[node]:
            counter += 1
            child_g = g + edge_cost
            heapq.heappush(priority_queue, (child_g + h[child], counter, child, path + [child], child_g))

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
    path, cost, expanded = a_star(graph, h, "S", "G")

    print("Order of popped nodes:", " ".join(expanded))
    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
