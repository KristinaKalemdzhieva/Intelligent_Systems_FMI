# Implementation of Iterative Deepening A* (IDA*)

def dfs_with_threshold(graph, h, node, goal, path, g, threshold):
    """
    DFS that cuts every node with f(n) = g(n) + h(n) > threshold.
    Returns (path, cost) if the goal is found,
    otherwise (None, the smallest f among the cut nodes).

    """

    f = g + h[node]

    # Cut the node - its f is over the threshold:
    if f > threshold:
        return None, f

    if node == goal:
        return path, g

    min_cut_f = float("inf")

    for child, edge_cost in graph[node]:
        result_path, value = dfs_with_threshold(graph, h, child, goal, path + [child], g + edge_cost, threshold)

        if result_path is not None:
            return result_path, value

        min_cut_f = min(min_cut_f, value)

    return None, min_cut_f


def ida_star(graph, h, start, goal):
    """
    IDA* - like IDS, but the limit is on f(n), not on the depth:
        -> The threshold starts at f(S) = h(S).
        -> Run DFS that cuts every node with f(n) > threshold.
        -> If the goal is not found, the new threshold is the smallest f among the cut nodes.

    """

    # 1) The threshold in the beginning is f(S):
    threshold = h[start]

    while True:
        print(f"threshold = {threshold}")

        # 2) DFS that cuts every node with f > threshold:
        path, value = dfs_with_threshold(graph, h, start, goal, [start], 0, threshold)

        # 3) If we found the goal - we are done:
        if path is not None:
            return path, value

        # No node was cut - there is no solution:
        if value == float("inf"):
            return None, None

        # 4) The new threshold is the smallest f among the cut nodes:
        threshold = value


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
    path, cost = ida_star(graph, h, "S", "G")

    print("Path:", " -> ".join(path))
    print("Cost:", cost)


if __name__ == "__main__":
    main()
