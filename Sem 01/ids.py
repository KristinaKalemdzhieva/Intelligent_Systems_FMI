# Implementation of Iterative Deepening Search (IDS)

def dls(tree, start, goals, limit):
    """
    Depth-Limited Search - DFS that does not go deeper than limit.
    (the same as in dls.py)

    """

    stack = [(start, [start], 0, 0)]
    expanded = []

    while stack:
        node, path, cost, depth = stack.pop()
        expanded.append(node)

        if node in goals:
            return path, cost, expanded

        if depth < limit:
            for child, edge_cost in reversed(tree[node]):
                stack.append((child, path + [child], cost + edge_cost, depth + 1))

    return None, None, expanded


def ids(tree, start, goals, max_depth):
    """
    Iterative Deepening Search - run DLS with l = 0, 1, 2, ...
    Every iteration starts again from the root.
    The first iteration that finds a goal finds it at the smallest possible depth.

    """

    for limit in range(max_depth + 1):
        path, cost, expanded = dls(tree, start, goals, limit)
        print(f"l = {limit}: {' '.join(expanded)}")

        if path is not None:
            return path, cost

    return None, None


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

    # The deepest node in the tree is at depth 3
    path, cost = ids(tree, "S", goals, max_depth=3)

    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
