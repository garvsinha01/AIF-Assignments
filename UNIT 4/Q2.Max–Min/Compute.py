R = [
    [0.2, 0.5, 0.7],
    [0.6, 0.3, 0.8]
]

S = [
    [0.4, 0.9],
    [0.7, 0.5],
    [0.8, 0.6]
]

rows = len(R)
cols = len(S[0])
common = len(S)

result = []

for i in range(rows):
    row = []
    for j in range(cols):
        values = []
        for k in range(common):
            values.append(min(R[i][k], S[k][j]))
        row.append(max(values))
    result.append(row)

print("Fuzzy Relation Matrix R:")
for row in R:
    print(row)

print("\nFuzzy Relation Matrix S:")
for row in S:
    print(row)

print("\nMax-Min Composition (R o S):")
for row in result:
    print(row)
