# Implementation of Breadth-First Search (BFS)

from collections import deque


def bfs(tree, start, goals):
    """
    Breadth-First Search - always expand the node that was added first.
    The frontier is a queue (deque - we push at the end and pop from the front),
    so the tree is explored level by level.
    The goal test is done when a node is popped from the frontier, not when it is added.

    """

    # 1) Put the start node in the frontier
    # each element is (node, path to the node, cost of the path)
    queue = deque([(start, [start], 0)])
    expanded = []

    while queue:
        # 2) Pop the first added node
        node, path, cost = queue.popleft()
        expanded.append(node)

        # 3) If it is a goal - we found a solution
        if node in goals:
            return path, cost, expanded

        # 4) Otherwise add its children at the end of the queue
        for child, edge_cost in tree[node]:
            queue.append((child, path + [child], cost + edge_cost))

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

    path, cost, expanded = bfs(tree, "S", goals)

    print("Order of popped nodes:", " ".join(expanded))
    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
