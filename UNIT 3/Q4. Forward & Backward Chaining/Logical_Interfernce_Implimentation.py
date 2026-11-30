rules = {
    'no_power': ['power_issue'],
    'power_issue': ['check_power_cable'],
    'slow_system': ['performance_issue'],
    'performance_issue': ['check_ram'],
    'no_internet': ['network_issue'],
    'network_issue': ['check_router'],
    'software_crash': ['software_issue']
}

facts = []

def forward_chaining():
    known = facts.copy()

    while True:
        new_fact = False

        for condition, results in rules.items():
            if condition in known:
                for result in results:
                    if result not in known:
                        known.append(result)
                        new_fact = True

        if not new_fact:
            break

    return known

# Backward Chaining
def backward_chaining(goal):
    if goal in facts:
        return True

    for condition, results in rules.items():
        if goal in results:
            if backward_chaining(condition):
                return True

    return False

print("================================")
print("   IT HELPDESK ASSISTANT")
print("================================")

print("\nSelect your computer problem:")
print("1. Computer not turning on")
print("2. System running slowly")
print("3. No internet connection")
print("4. Software crashing")

choice = input("\nEnter your choice: ")

problems = {
    '1': 'no_power',
    '2': 'slow_system',
    '3': 'no_internet',
    '4': 'software_crash'
}

if choice in problems:
    facts.append(problems[choice])

    print("\nForward Chaining Results:")
    print(forward_chaining())

    print("\nBackward Chaining Results:")
    goal = input("Enter diagnosis goal: ").lower()

    if backward_chaining(goal):
        print("Diagnosis confirmed:", goal)
    else:
        print("Diagnosis cannot be confirmed.")
else:
    print("Invalid choice!")
