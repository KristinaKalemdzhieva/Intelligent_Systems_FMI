# Implementation of a basic Genetic Algorithm for the Knapsack problem

import random

population_size = 20
generations_count = 50
mutation_rate = 0.1
tournament_size = 3


def get_fitness(chromosome, items, capacity):
    """
    Fitness = the total value of the chosen items.
    If the items are too heavy for the knapsack, the solution is not valid -> fitness 0.

    """

    total_weight = 0
    total_value = 0

    for gene, (weight, value) in zip(chromosome, items):
        if gene == 1:
            total_weight += weight
            total_value += value

    if total_weight > capacity:
        return 0

    return total_value


def tournament_selection(population, fitness_scores):
    """
    Choose tournament_size random chromosomes - the best of them becomes a parent.

    """

    tournament = random.sample(range(len(population)), tournament_size)
    winner = max(tournament, key=lambda i: fitness_scores[i])

    return population[winner]


def one_point_crossover(p1, p2):
    """
    Binary encoding - every combination of 0 and 1 is valid,
    so we just swap the tails of the parents after a random cut.

    """

    cut = random.randint(1, len(p1) - 1)

    return p1[:cut] + p2[cut:], p2[:cut] + p1[cut:]


def mutate(chromosome):
    """
    With probability mutation_rate flip one random gene (0 -> 1 or 1 -> 0).

    """

    chromosome = chromosome[:]

    if random.random() < mutation_rate:
        i = random.randint(0, len(chromosome) - 1)
        chromosome[i] = 1 - chromosome[i]

    return chromosome


def genetic_algorithm(items, capacity):
    """
    The cycle of the Genetic Algorithm:
        -> Create a random initial population.
        -> Evaluate every chromosome with the fitness function.
        -> Selection, crossover and mutation -> the children become the new population.
        -> Repeat for generations_count generations and return the best chromosome.

    """

    n = len(items)

    # 1) Initial population - random chromosomes (1 = take the item, 0 = do not take it)
    population = [[random.randint(0, 1) for _ in range(n)] for _ in range(population_size)]

    best_chromosome = None
    best_fitness = -1

    for generation in range(generations_count):
        # 2) Evaluate every chromosome
        fitness_scores = [get_fitness(c, items, capacity) for c in population]

        # Remember the best solution so far
        for chromosome, fitness in zip(population, fitness_scores):
            if fitness > best_fitness:
                best_chromosome, best_fitness = chromosome, fitness

        if generation % 10 == 0:
            print(f"Generation {generation}: best value = {best_fitness}")

        new_population = []

        while len(new_population) < population_size:
            # 3) Selection
            parent1 = tournament_selection(population, fitness_scores)
            parent2 = tournament_selection(population, fitness_scores)

            # 4) Crossover
            child1, child2 = one_point_crossover(parent1, parent2)

            # 5) Mutation
            new_population.append(mutate(child1))
            new_population.append(mutate(child2))

        # 6) The children become the new population
        population = new_population[:population_size]

    return best_chromosome, best_fitness


def main():
    # (weight, value) of every item
    items = [(12, 4), (2, 2), (1, 1), (4, 10), (1, 2), (3, 6), (6, 7), (5, 3)]
    capacity = 15

    chromosome, value = genetic_algorithm(items, capacity)

    print("\nBest chromosome:", " ".join(map(str, chromosome)))
    print("Items taken:", [i + 1 for i, gene in enumerate(chromosome) if gene == 1])
    print("Total value:", value)


if __name__ == "__main__":
    main()
