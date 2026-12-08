# Implementation of the selection methods for Genetic Algorithms

import random


def roulette_wheel_selection(population, fitness_scores, num_parents):
    """
    Roulette Wheel Selection - every chromosome is chosen with probability
    proportional to its fitness: p(i) = fitness(i) / sum of all fitness values.
    A good chromosome can be chosen more than once.

    """

    # 1) The sum of the fitness values
    total = sum(fitness_scores)

    parents = []

    for _ in range(num_parents):
        # 2) Spin the wheel - a random number in [0, total)
        r = random.uniform(0, total)

        # 3) Find the chromosome in whose interval r falls
        current = 0
        for chromosome, fitness in zip(population, fitness_scores):
            current += fitness
            if r < current:
                parents.append(chromosome)
                break

    return parents


def stochastic_universal_sampling(population, fitness_scores, num_parents, start=None):
    """
    SUS - the roulette is spun only once, with num_parents pointers at equal distance.

    """

    total = sum(fitness_scores)

    # 1) The distance between the pointers
    distance = total / num_parents

    # 2) A random start in [0, distance)
    if start is None:
        start = random.uniform(0, distance)

    # 3) The pointers are at start, start + distance, start + 2 * distance, ...
    pointers = [start + i * distance for i in range(num_parents)]

    parents = []
    current = 0
    index = 0

    for chromosome, fitness in zip(population, fitness_scores):
        current += fitness

        # Take this chromosome for every pointer that falls in its interval
        while index < num_parents and pointers[index] < current:
            parents.append(chromosome)
            index += 1

    return parents


def tournament_selection(population, fitness_scores, num_parents, k):
    """
    Tournament Selection - choose k random chromosomes (a tournament)
    and the best of them becomes a parent. Repeat for every parent.

    """

    parents = []

    for _ in range(num_parents):
        # 1) Choose k random chromosomes
        tournament = random.sample(range(len(population)), k)

        # 2) The best of them wins
        winner = max(tournament, key=lambda i: fitness_scores[i])
        parents.append(population[winner])

    return parents


def rank_selection(population, fitness_scores, num_parents):
    """
    Rank-Based Selection - we use the place in the ranking, not the fitness itself.
    The worst gets rank 1, the best gets rank N, and p(i) = rank(i) / (1 + 2 + ... + N).

    """

    # 1) Sort by fitness in ascending order
    order = sorted(range(len(population)), key=lambda i: fitness_scores[i])

    # 2) Give ranks 1, 2, ..., N
    ranks = [0] * len(population)
    for rank, i in enumerate(order, start=1):
        ranks[i] = rank

    # 3) Choose like the roulette, but with the ranks instead of the fitness values
    return roulette_wheel_selection(population, ranks, num_parents)


def truncation_selection(population, fitness_scores, num_parents, top_percent):
    """
    Truncation - keep only the top X% and choose the parents from them with equal probability.

    """

    order = sorted(range(len(population)), key=lambda i: fitness_scores[i], reverse=True)
    keep_count = max(1, int(len(population) * top_percent))

    best = [population[i] for i in order[:keep_count]]

    return [random.choice(best) for _ in range(num_parents)]


def elitism(population, fitness_scores, elite_count):
    """
    Elitism - the best elite_count chromosomes go to the next generation without change.
    It is not a way to choose parents - it is used together with another selection method.

    """

    order = sorted(range(len(population)), key=lambda i: fitness_scores[i], reverse=True)

    return [population[i] for i in order[:elite_count]]


def main():
    # The population from the README
    population = ['A', 'B', 'C', 'D', 'E']
    fitness_scores = [10, 20, 30, 25, 15]  # higher is better

    print("Roulette:  ", roulette_wheel_selection(population, fitness_scores, 4))
    print("SUS (start = 8):", stochastic_universal_sampling(population, fitness_scores, 4, start=8))
    print("Tournament (k = 3):", tournament_selection(population, fitness_scores, 4, k=3))
    print("Rank:      ", rank_selection(population, fitness_scores, 4))
    print("Truncation (top 40%):", truncation_selection(population, fitness_scores, 4, 0.4))
    print("Elitism (best 2):", elitism(population, fitness_scores, 2))


if __name__ == "__main__":
    main()
