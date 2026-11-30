from collections import deque
import heapq

graph = {
    'A': [('B', 1), ('C', 2)],
    'B': [('D', 3), ('E', 2)],
    'C': [('F', 2)],
    'D': [],
    'E': [('G', 1)],
    'F': [('G', 3)],
    'G': []
}

heuristic = {
    'A': 4, 'B': 3, 'C': 3,
    'D': 2, 'E': 1, 'F': 2, 'G': 0
}

# BFS
def bfs(start, goal):
    queue = deque([[start]])
    visited = set()

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor, cost in graph[node]:
                if neighbor not in visited:
                    queue.append(path + [neighbor])
    return None

# DFS
def dfs(start, goal):
    stack = [[start]]
    visited = set()

    while stack:
        path = stack.pop()
        node = path[-1]

        if node == goal:
            return path

        if node not in visited:
            visited.add(node)
            for neighbor, cost in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(path + [neighbor])
    return None

# A* Search
def astar(start, goal):
    pq = [(heuristic[start], 0, start, [start])]
    visited = {}

    while pq:
        f, g, node, path = heapq.heappop(pq)

        if node == goal:
            return path

        if node in visited and visited[node] <= g:
            continue

        visited[node] = g

        for neighbor, cost in graph[node]:
            new_g = g + cost
            new_f = new_g + heuristic[neighbor]

            heapq.heappush(
                pq, (new_f, new_g, neighbor, path + [neighbor])
            )

    return None

start = 'A'
goal = 'G'

print("BFS Path:", bfs(start, goal))
print("DFS Path:", dfs(start, goal))
print("A* Path:", astar(start, goal))
