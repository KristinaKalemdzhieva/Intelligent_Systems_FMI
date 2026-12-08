# Implementation of Minimax

def is_terminal(node):
    """
    In our example the game tree is a nested list - the leaves (end states) are numbers.
    In a real game here we check if the game is over (win, loss or draw).

    """

    return isinstance(node, int)


def evaluate(node):
    """
    The score of an end state. In a real game we calculate it from the board,
    e.g. X wins -> +1, O wins -> -1, draw -> 0.

    """

    return node


def get_children(node):
    """
    The states we can reach with one move. In a real game we generate them from the board.

    """

    return node


def minimax(node, is_max_turn):
    """
    Minimax - DFS, in which every node returns a number:
        -> An end state returns its score.
        -> MAX returns the biggest value of its children.
        -> MIN returns the smallest value of its children.

    """

    # 1) End state - return its score
    if is_terminal(node):
        return evaluate(node)

    # 2) MAX is on turn - take the maximum of the children
    if is_max_turn:
        best = float("-inf")

        for child in get_children(node):
            best = max(best, minimax(child, False))

        return best

    # 3) MIN is on turn - take the minimum of the children
    best = float("inf")

    for child in get_children(node):
        best = min(best, minimax(child, True))

    return best


def main():
    # The game tree from the README: MAX -> MIN -> MAX -> leaves
    game_tree = [
        [
            [-1, 3],
            [5, 1]
        ],
        [
            [-6, -4],
            [0, 9]
        ]
    ]

    # 4) In the root (MAX) choose the move that leads to the best value
    values = [minimax(child, False) for child in game_tree]
    best_move = values.index(max(values))

    print("Values of the MIN nodes:", values)
    print("Value of the root:", max(values))
    print("Best move for MAX:", "left" if best_move == 0 else "right")


if __name__ == "__main__":
    main()
