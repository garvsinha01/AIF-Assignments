from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['G'],
    'F': ['G'],
    'G': []
}

def intelligent_agent(start, goal):
    visited = set()
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        state = path[-1]

        print("Agent visiting:", state)

        if state == goal:
            return path

        if state not in visited:
            visited.add(state)

            for next_state in graph[state]:
                if next_state not in visited:
                    queue.append(path + [next_state])

    return None

start = input("Enter initial state: ").upper()
goal = input("Enter goal state: ").upper()

if start in graph and goal in graph:
    result = intelligent_agent(start, goal)

    if result:
        print("\nGoal Reached!")
        print("Path:", " -> ".join(result))
        print("Total Steps:", len(result) - 1)
    else:
        print("Goal not reachable!")
else:
    print("Invalid state!")
