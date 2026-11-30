engineers = ['E1', 'E2', 'E3']
production_lines = ['Assembly', 'Welding', 'Packaging']
shifts = ['Morning', 'Evening']


skills = {
    'E1': ['Assembly', 'Packaging'],
    'E2': ['Welding', 'Assembly'],
    'E3': ['Packaging', 'Welding']
}

machine_availability = {
    'Assembly': ['Morning', 'Evening'],
    'Welding': ['Morning'],
    'Packaging': ['Evening']
}

assignment = {}

def is_valid(engineer, line, shift):
    if line not in skills[engineer]:
        return False

    if shift not in machine_availability[line]:
        return False

    for e, l, s in assignment.values():
        if e == engineer and s == shift:
            return False

        if l == line and s == shift:
            return False

    return True

def solve(index):
    if index == len(production_lines):
        return True

    line = production_lines[index]

    for engineer in engineers:
        for shift in shifts:
            if is_valid(engineer, line, shift):
                assignment[line] = (engineer, line, shift)

                if solve(index + 1):
                    return True

                del assignment[line]

    return False

if solve(0):
    print("Smart Manufacturing Shift Allocation:")
    for line, (engineer, _, shift) in assignment.items():
        print(line, ":", engineer, "-", shift)
else:
    print("No valid allocation found!")
