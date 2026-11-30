def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar(start, goal):
    open_list = [start]
    came_from = {}
    g_score = {start: 0}

    while open_list:
        current = min(open_list, key=lambda x: g_score[x] + heuristic(x, goal))

        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1]

        open_list.remove(current)

        for dx, dy in [(0,1), (0,-1), (1,0), (-1,0)]:
            neighbor = (current[0] + dx, current[1] + dy)

            if not (0 <= neighbor[0] <= 4 and 0 <= neighbor[1] <= 4):
                continue

            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                if neighbor not in open_list:
                    open_list.append(neighbor)

    return None

start = (0, 0)
goal = (4, 4)

path = astar(start, goal)

print("A* Search Path:")
if path:
    print(path)
    print("Total Cost:", len(path) - 1)
else:
    print("No path found!")
