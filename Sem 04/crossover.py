# Implementation of the crossover methods for Genetic Algorithms

import random


def one_point_crossover(p1, p2, cut):
    """
    One-point crossover for permutations:
        -> Copy the first part of p1 (up to cut).
        -> Go through p2 from left to right and add only the genes that are not in the child yet.

    """

    child = p1[:cut]

    for gene in p2:
        if gene not in child:
            child.append(gene)

    return child


def two_point_crossover(p1, p2, cut1, cut2):
    """
    Two-point crossover for permutations:
        -> Copy the segment of p1 between the two points on the same positions.
        -> Read p2 starting after the second point (and wrapping to the beginning),
           skipping the genes that are already in the child.
        -> Fill the empty positions, also starting after the second point and wrapping.

    """

    n = len(p1)
    child = [None] * n

    # 1) Copy the segment from p1:
    child[cut1:cut2] = p1[cut1:cut2]

    # 2) The genes of p2 starting after the second point, without the ones we already have:
    p2_order = p2[cut2:] + p2[:cut2]
    remaining = [gene for gene in p2_order if gene not in child]

    # 3) The empty positions, starting after the second point:
    empty_positions = list(range(cut2, n)) + list(range(0, cut1))

    for position, gene in zip(empty_positions, remaining):
        child[position] = gene

    return child


def uniform_crossover(p1, p2, mask=None):
    """
    Uniform crossover (for binary encoding):
    for every gene a mask decides from which parent we take it -
    1 = from p1, 0 = from p2. The second child takes the opposite.

    """

    if mask is None:
        mask = [random.randint(0, 1) for _ in range(len(p1))]

    child1 = [p1[i] if mask[i] == 1 else p2[i] for i in range(len(p1))]
    child2 = [p2[i] if mask[i] == 1 else p1[i] for i in range(len(p1))]

    return child1, child2


def pmx_crossover(p1, p2, cut1, cut2):
    """
    PMX (Partially-Mapped Crossover):
        -> Copy the segment from p1.
        -> Write down the mapping by the positions in the segment: p1[i] -> p2[i].
        -> Take the other positions from p2. If the gene is already in the segment,
           follow the mapping until we get out of it.

    """

    n = len(p1)
    child = [None] * n

    # 1) Copy the segment from p1:
    child[cut1:cut2] = p1[cut1:cut2]

    # 2) The mapping p1[i] -> p2[i] for the positions in the segment:
    mapping = {}
    for i in range(cut1, cut2):
        mapping[p1[i]] = p2[i]

    # 3) The other positions - from p2, following the mapping if needed:
    for i in list(range(0, cut1)) + list(range(cut2, n)):
        gene = p2[i]

        while gene in mapping:
            gene = mapping[gene]

        child[i] = gene

    return child


def cycle_crossover(p1, p2):
    """
    Cycle crossover - every gene stays on the same position as in one of the parents.
        -> Find a cycle: start from a position, look at the gene of p2 under it,
           find this gene in p1, and continue until we come back to the start.
        -> The odd cycles are taken from p1, the even cycles - from p2.

    """

    n = len(p1)
    child = [None] * n

    # The position of every gene in p1
    position_in_p1 = {gene: i for i, gene in enumerate(p1)}

    cycle_number = 0

    for start in range(n):
        # The position is already in some cycle:
        if child[start] is not None:
            continue

        cycle_number += 1

        # 1) Find all positions of the cycle:
        cycle_positions = []
        position = start

        while True:
            cycle_positions.append(position)
            position = position_in_p1[p2[position]]

            if position == start:
                break

        # 2) The odd cycles are from p1, the even ones - from p2:
        parent = p1 if cycle_number % 2 == 1 else p2

        for position in cycle_positions:
            child[position] = parent[position]

    return child


def main():
    # The examples from the README
    print("One-point:", one_point_crossover([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], 3),
          one_point_crossover([5, 4, 3, 2, 1], [1, 2, 3, 4, 5], 3))

    print("Two-point:", two_point_crossover([1, 2, 3, 4, 5], [5, 4, 3, 2, 1], 1, 4))

    print("Uniform:  ", *uniform_crossover([1, 0, 1, 1, 0, 0, 1, 0],
                                           [0, 1, 1, 0, 1, 1, 0, 0],
                                           mask=[1, 0, 0, 1, 1, 0, 1, 0]))

    print("PMX:      ", pmx_crossover([1, 2, 3, 4, 5, 6, 7, 8], [3, 7, 5, 1, 6, 8, 2, 4], 3, 6))

    print("Cycle:    ", cycle_crossover([1, 2, 3, 4, 5, 6, 7, 8], [3, 7, 5, 1, 6, 8, 2, 4]))


if __name__ == "__main__":
    main()
