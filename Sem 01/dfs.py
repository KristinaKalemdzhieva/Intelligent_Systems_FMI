# Implementation of Depth-First Search (DFS)

def dfs(tree, start, goals):
    """
    Depth-First Search - always expand the most recently added node.
    The frontier is a stack (a Python list - we push and pop from the end).
    The goal test is done when a node is popped from the frontier, not when it is added.

    """

    # 1) Put the start node in the frontier
    # each element is (node, path to the node, cost of the path)
    stack = [(start, [start], 0)]
    expanded = []

    while stack:
        # 2) Pop the last added node
        node, path, cost = stack.pop()
        expanded.append(node)

        # 3) If it is a goal - we found a solution
        if node in goals:
            return path, cost, expanded

        # 4) Otherwise push its children
        # (in reversed order, so that the leftmost child is popped first)
        for child, edge_cost in reversed(tree[node]):
            stack.append((child, path + [child], cost + edge_cost))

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

    path, cost, expanded = dfs(tree, "S", goals)

    print("Order of popped nodes:", " ".join(expanded))
    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
