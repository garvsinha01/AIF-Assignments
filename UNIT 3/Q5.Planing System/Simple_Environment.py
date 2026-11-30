warehouse = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],
    'C': ['A', 'D'],
    'D': ['B', 'C', 'E'],
    'E': ['D']
}

from collections import deque

def shortest_path(start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)

            for neighbor in warehouse[node]:
                if neighbor not in visited:
                    queue.append(path + [neighbor])

    return []

tasks = ['B', 'C', 'E']
current = 'A'
route = [current]
total_distance = 0

while tasks:
    nearest = min(tasks, key=lambda x: len(shortest_path(current, x)))
    path = shortest_path(current, nearest)

    route.extend(path[1:])
    total_distance += len(path) - 1

    current = nearest
    tasks.remove(nearest)

print("Warehouse Robot Task Planner")
print("\nDelivery Sequence:", route)
print("Total Distance:", total_distance)
print("All packages delivered successfully!")
