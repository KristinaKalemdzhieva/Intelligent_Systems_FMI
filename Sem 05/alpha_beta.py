# Implementation of Minimax with Alpha-beta pruning

def is_terminal(node):
    # The leaves (end states) of the game tree are numbers
    return isinstance(node, int)


def get_children(node):
    return node


def alpha_beta(node, alpha, beta, is_max_turn, evaluated):
    """
    Minimax with Alpha-beta pruning - the same answer as minimax, but with less work:
        -> alpha - the best value MAX has already guaranteed (starts at -inf, only grows)
        -> beta  - the best value MIN has already guaranteed (starts at +inf, only goes down)
        -> If beta <= alpha - stop, the other children cannot change the result.
    Every node passes its alpha and beta down to its children.

    """

    if is_terminal(node):
        evaluated.append(node)
        return node

    if is_max_turn:
        best = float("-inf")

        for child in get_children(node):
            best = max(best, alpha_beta(child, alpha, beta, False, evaluated))

            # MAX after every child
            alpha = max(alpha, best)

            # The walls met - cut the other children
            if beta <= alpha:
                break

        return best

    best = float("inf")

    for child in get_children(node):
        best = min(best, alpha_beta(child, alpha, beta, True, evaluated))

        # MIN after every child
        beta = min(beta, best)

        # The walls met - cut the other children
        if beta <= alpha:
            break

    return best


def run(game_tree, name):
    evaluated = []

    # The first call is always with alpha = -inf, beta = +inf and the player on turn in the root (MAX)
    value = alpha_beta(game_tree, float("-inf"), float("inf"), True, evaluated)

    print(name)
    print("    Value of the root:", value)
    print(f"    Evaluated leaves ({len(evaluated)} / 8):", evaluated)


def main():
    # The game tree from the README - the best order of the leaves
    best_order = [
        [
            [-1, 3],
            [5, 1]
        ],
        [
            [-6, -4],
            [0, 9]
        ]
    ]

    # The same 8 leaves in the worst order
    worst_order = [
        [
            [9, 0],
            [-4, -6]
        ],
        [
            [5, 1],
            [3, -1]
        ]
    ]

    run(best_order, "Best order:")
    run(worst_order, "Worst order:")


if __name__ == "__main__":
    main()
