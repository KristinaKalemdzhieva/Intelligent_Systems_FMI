# Implementation of Uniform-Cost Search (UCS)

import heapq


def ucs(tree, start, goals):
    """
    Uniform-Cost Search - always expand the node with the smallest path cost so far.
    The frontier is a priority queue (heapq), ordered by the path cost.
    The goal test is done when a node is popped from the frontier, not when it is added -
    otherwise we could stop at a more expensive solution.

    """

    # The counter breaks ties: on equal cost the node that was added earlier is popped first
    counter = 0

    # 1) Put the start node in the frontier
    # each element is (cost of the path, counter, node, path to the node)
    priority_queue = [(0, counter, start, [start])]
    expanded = []

    while priority_queue:
        # 2) Pop the node with the smallest path cost
        cost, _, node, path = heapq.heappop(priority_queue)
        expanded.append(node)

        # 3) If it is a goal - we found the optimal solution
        if node in goals:
            return path, cost, expanded

        # 4) Otherwise add its children with their new path cost
        for child, edge_cost in tree[node]:
            counter += 1
            heapq.heappush(priority_queue, (cost + edge_cost, counter, child, path + [child]))

    return None, None, expanded


def main():
    # The search tree from the README: node -> [(child, edge cost), ...] from left to right
    tree = {
        "S": [("A", 1), ("B", 4), ("C", 2)],
        "A": [("D", 2), ("E", 3)],
        "B": [],
        "C": [("F", 1), ("G2", 5)],
        "D": [("G1", 1)],
        "E": [],
        "F": [],
        "G1": [],
        "G2": [],
    }
    goals = {"G1", "G2"}

    path, cost, expanded = ucs(tree, "S", goals)

    print("Order of popped nodes:", " ".join(expanded))
    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
