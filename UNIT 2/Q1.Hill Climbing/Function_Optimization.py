
def objective_function(x):
    return -(x - 5) ** 2 + 25

def hill_climbing(start):
    current = start
    step = 0.1

    while True:
        left = current - step
        right = current + step

        if objective_function(left) > objective_function(current):
            current = left
        elif objective_function(right) > objective_function(current):
            current = right
        else:
            break

    return current, objective_function(current)

start = float(input("Enter starting value: "))

best_x, best_value = hill_climbing(start)

print("\nOptimal Solution:")
print("X =", round(best_x, 2))
print("Maximum Value =", round(best_value, 2))
