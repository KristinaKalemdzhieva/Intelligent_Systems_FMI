# Implementation of the mutation operators for Genetic Algorithms

import random


def swap_mutation(chromosome, i, j):
    """
    Swap - swap the genes on positions i and j.

    """

    mutated = chromosome[:]
    mutated[i], mutated[j] = mutated[j], mutated[i]

    return mutated


def insertion_mutation(chromosome, i, j):
    """
    Insertion - take out the gene on position i and insert it on position j.

    """

    mutated = chromosome[:]
    gene = mutated.pop(i)
    mutated.insert(j, gene)

    return mutated


def reverse_mutation(chromosome, i, j):
    """
    Reverse - reverse the whole segment between positions i and j (both included).

    """

    mutated = chromosome[:]
    mutated[i:j + 1] = reversed(mutated[i:j + 1])

    return mutated


def mutate(chromosome, mutation_rate):
    """
    For every child we "toss a coin" - with probability mutation_rate
    we apply a mutation (here swap) on two random positions.

    """

    if random.random() < mutation_rate:
        i, j = random.sample(range(len(chromosome)), 2)
        return swap_mutation(chromosome, i, j)

    return chromosome


def main():
    # The example from the README
    chromosome = [2, 1, 5, 4, 3]

    print("swap(1, 3):     ", swap_mutation(chromosome, 1, 3))
    print("insertion(1, 3):", insertion_mutation(chromosome, 1, 3))
    print("reverse(1, 3):  ", reverse_mutation(chromosome, 1, 3))


if __name__ == "__main__":
    main()
