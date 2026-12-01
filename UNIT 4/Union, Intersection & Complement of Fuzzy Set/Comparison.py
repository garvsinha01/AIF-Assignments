A = {'a': 0.2, 'b': 0.5, 'c': 0.7, 'd': 0.9}
B = {'a': 0.6, 'b': 0.3, 'c': 0.8, 'd': 0.4}

print("Fuzzy Set A:", A)
print("Fuzzy Set B:", B)

union = {x: max(A[x], B[x]) for x in A}

intersection = {x: min(A[x], B[x]) for x in A}

complement_A = {x: 1 - A[x] for x in A}
complement_B = {x: 1 - B[x] for x in B}

print("\nUnion of A and B:", union)
print("Intersection of A and B:", intersection)
print("Complement of A:", complement_A)
print("Complement of B:", complement_B)
