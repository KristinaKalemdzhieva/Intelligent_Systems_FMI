# Implementation of Greedy Best-first search

import heapq


def greedy_search(graph, h, start, goal):
    """
    Greedy Best-first search - works exactly like UCS,
    but the priority queue is ordered by the heuristic h(n), not by the path cost.
    We always pop the node that looks closest to the goal.

    """

    # The counter breaks ties: on equal h the node that was added earlier is popped first
    counter = 0

    # 1. Put the start node in the frontier:
    # each element is (h of the node, counter, node, path to the node, cost of the path)
    priority_queue = [(h[start], counter, start, [start], 0)]
    expanded = []

    while priority_queue:
        # 2. Pop the node with the smallest h:
        _, _, node, path, cost = heapq.heappop(priority_queue)
        expanded.append(node)

        # 3. If it is the goal - we found a solution (not necessarily the cheapest one):
        if node == goal:
            return path, cost, expanded

        # 4. Otherwise add its children - ordered only by their h:
        for child, edge_cost in graph[node]:
            counter += 1
            heapq.heappush(priority_queue, (h[child], counter, child, path + [child], cost + edge_cost))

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
    path, cost, expanded = greedy_search(graph, h, "S", "G")

    print("Order of popped nodes:", " ".join(expanded))
    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
