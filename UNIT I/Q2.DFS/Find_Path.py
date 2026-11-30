graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': [],
    'G': []
}

def dfs(graph, start, goal):
    visited = set()
    stack = [[start]]

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(path + [neighbor])

    return None

start = input("Enter starting node: ").upper()
goal = input("Enter goal node: ").upper()

if start in graph and goal in graph:
    path = dfs(graph, start, goal)

    if path:
        print("Path Found:")
        print(" -> ".join(path))
    else:
        print("No path found!")
else:
    print("Invalid node!")
