# Implementation of Depth-Limited Search (DLS)

def dls(tree, start, goals, limit):
    """
    Depth-Limited Search - DFS with a depth limit l.
    Nodes at depth l are treated as if they have no children,
    so the search never goes deeper than l.

    """

    # 1) Put the start node in the frontier
    # each element is (node, path to the node, cost of the path, depth of the node)
    stack = [(start, [start], 0, 0)]
    expanded = []

    while stack:
        # 2) Pop the last added node
        node, path, cost, depth = stack.pop()
        expanded.append(node)

        # 3) If it is a goal - we found a solution
        if node in goals:
            return path, cost, expanded

        # 4) Push its children only if we have not reached the limit
        if depth < limit:
            for child, edge_cost in reversed(tree[node]):
                stack.append((child, path + [child], cost + edge_cost, depth + 1))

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
    limit = 2

    path, cost, expanded = dls(tree, "S", goals, limit)

    print(f"l = {limit}")
    print("Order of popped nodes:", " ".join(expanded))

    if path is None:
        print("No solution within this limit")
    else:
        print("Path:", " -> ".join(path))
        print("Cost:", cost)


if __name__ == "__main__":
    main()
