def hill_climbing(start):
    def f(x):
        return -(x - 5) ** 2 + 25

    current = start
    step = 0.1

    while True:
        if f(current + step) > f(current):
            current += step
        elif f(current - step) > f(current):
            current -= step
        else:
            break

    return current, f(current)

def backtracking():
    colors = ['Red', 'Green', 'Blue']
    regions = ['A', 'B', 'C']

    neighbors = {
        'A': ['B', 'C'],
        'B': ['A', 'C'],
        'C': ['A', 'B']
    }

    assignment = {}

    def solve(index):
        if index == len(regions):
            return True

        region = regions[index]

        for color in colors:
            if all(assignment.get(n) != color
                   for n in neighbors[region]):
                assignment[region] = color

                if solve(index + 1):
                    return True

                del assignment[region]

        return False

    if solve(0):
        return assignment
    return None

x, value = hill_climbing(2)

print("Hill Climbing:")
print("Optimal X:", round(x, 2))
print("Maximum Value:", round(value, 2))

print("\nBacktracking:")
print("Map Coloring Solution:", backtracking())
