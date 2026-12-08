# Implementation of Backtracking for CSP - coloring the map of Australia

def is_consistent(variable, value, assignment, neighbours):
    """
    Check if variable = value does not violate the constraints
    with the variables that already have a value.
    Constraint: neighbouring regions must have different colors.

    """

    for neighbour in neighbours[variable]:
        if assignment.get(neighbour) == value:
            return False

    return True


def backtracking(assignment, variables, domains, neighbours, depth=0):
    """
    Backtracking - DFS that assigns one variable on each level of the search tree.
        -> Take the next variable without a value (the order of the variables is fixed).
        -> Try every value from its domain that does not violate the constraints.
        -> If there is no valid value - go back (backtrack) and change the previous choice.

    """

    # All variables have a value - we found a solution:
    if len(assignment) == len(variables):
        return assignment

    # 1) Take the first variable without a value:
    variable = next(v for v in variables if v not in assignment)
    indent = "    " * depth

    # 2) Try every value from its domain:
    for value in domains[variable]:

        # 3) Continue only if the value does not violate the constraints:
        if is_consistent(variable, value, assignment, neighbours):
            print(f"{indent}{variable} = {value}")
            assignment[variable] = value

            result = backtracking(assignment, variables, domains, neighbours, depth + 1)

            if result is not None:
                return result

            # 4) Dead end deeper in the tree - undo the choice and try the next value:
            del assignment[variable]

    print(f"{indent}{variable} has no valid value -> backtrack")
    return None


def main():
    # The order of the variables from the README example
    variables = ["WA", "NSW", "NT", "Q", "SA", "V", "T"]
    domains = {variable: ["R", "G", "B"] for variable in variables}

    neighbours = {
        "WA": ["NT", "SA"],
        "NT": ["WA", "SA", "Q"],
        "SA": ["WA", "NT", "Q", "NSW", "V"],
        "Q": ["NT", "SA", "NSW"],
        "NSW": ["Q", "SA", "V"],
        "V": ["SA", "NSW"],
        "T": [],
    }

    solution = backtracking({}, variables, domains, neighbours)

    print("\nSolution:")
    for variable in variables:
        print(f"{variable} = {solution[variable]}")


if __name__ == "__main__":
    main()
