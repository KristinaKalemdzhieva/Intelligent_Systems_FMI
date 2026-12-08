# Implementation of Min-Conflicts for the N-Queens problem

import random

max_steps = 100

def print_board(N, queens):
    for row in range(N):
        print(" ".join("*" if queens[col] == row else "_" for col in range(N)))


def min_conflicts(N):
    """
    Min-Conflicts - local search on a complete (but invalid) assignment.
        -> Place one queen in every column on a random row.
        -> While there are conflicts: take a random conflicted queen and move it
           (in its column) to the row with the minimum number of conflicts.
        -> If it takes too long - start again with a new random placement.

    """

    while True:
        # 1) One queen in every column, on a random row:
        queens = [random.randint(0, N - 1) for _ in range(N)]

        # The 3 arrays for conflicts (the columns have no conflicts by modelling):
        rows_count = [0] * N                # queens on every row
        main_diag_count = [0] * (2 * N - 1)  # queens on every diagonal ↘ (index row - col + N - 1)
        anti_diag_count = [0] * (2 * N - 1)  # queens on every diagonal ↙ (index row + col)

        for col, row in enumerate(queens):
            rows_count[row] += 1
            main_diag_count[row - col + N - 1] += 1
            anti_diag_count[row + col] += 1

        def count_conflicts(row, col):
            # How many queens attack the cell (row, col) - O(1) thanks to the arrays
            # (if the queen of col is on this row, we do not count it)
            own = 1 if queens[col] == row else 0

            return (rows_count[row] - own +
                    main_diag_count[row - col + N - 1] - own +
                    anti_diag_count[row + col] - own)

        for _ in range(max_steps * N):
            conflicted = [col for col in range(N) if count_conflicts(queens[col], col) > 0]

            # 3) No conflicts (h = 0) - we found a solution:
            if not conflicted:
                return queens

            # 2) Take a random conflicted queen:
            col = random.choice(conflicted)

            # Find the rows in its column with the minimum number of conflicts:
            conflicts = [count_conflicts(row, col) for row in range(N)]
            min_count = min(conflicts)
            best_rows = [row for row in range(N) if conflicts[row] == min_count]

            # Move the queen there and update the arrays:
            old_row = queens[col]
            new_row = random.choice(best_rows)

            rows_count[old_row] -= 1
            main_diag_count[old_row - col + N - 1] -= 1
            anti_diag_count[old_row + col] -= 1

            queens[col] = new_row

            rows_count[new_row] += 1
            main_diag_count[new_row - col + N - 1] += 1
            anti_diag_count[new_row + col] += 1

        # Too many steps without a solution - start again


def main():
    N = 8

    queens = min_conflicts(N)

    print("Queens (row of the queen in every column):", queens)
    print_board(N, queens)


if __name__ == "__main__":
    main()
