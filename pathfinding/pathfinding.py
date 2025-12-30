import numpy as np
import heapq
maze = np.array([
    [1, 1, 0, 1],  # 1 = path, 0 = wall
    [0, 1, 1, 1],
    [1, 0, 1, 0],
    [1, 1, 1, 1]
])
from collections import deque
import numpy as np
rows, cols = maze.shape
def bfs(maze, start, goal):
    # BFS implementation
    rows, cols = maze.shape
    queue = deque([start])
    visited = set([start])
    parent = {start: None}  # For path reconstruction

    # 4-directional movement
    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while queue:
        r, c = queue.popleft()

        # Goal reached → reconstruct path
        if (r, c) == goal:
            path = []
            cur = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]  # reverse

        # Explore neighbors
        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            # Check bounds + walkable + not visited
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr, nc] == 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    queue.append((nr, nc))

    return None  # No path found

def dfs(maze, start, goal):
    # DFS implementation
    def dfs(maze, start, goal):
     rows, cols = maze.shape
    stack = [start]
    visited = set([start])
    parent = {start: None}

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while stack:
        r, c = stack.pop()

        # إذا وصلنا للهدف → نعيد بناء المسار
        if (r, c) == goal:
            path = []
            cur = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]

        # استكشاف الجيران
        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr, nc] == 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    stack.append((nr, nc))

    return None  # لا يوجد مسار

import heapq
import numpy as np

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])
def astar(maze, start, goal):
    # A* implementation
    rows, cols = maze.shape

    # priority queue: (f(n), node)
    pq = []
    heapq.heappush(pq, (0, start))

    g = {start: 0}
    parent = {start: None}

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while pq:
        f, current = heapq.heappop(pq)
        r, c = current

        # إذا وصلنا للهدف → نعيد بناء المسار
        if current == goal:
            path = []
            cur = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]

        # استكشاف الجيران
        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < rows and 0 <= nc < cols and maze[nr, nc] == 1:
                neighbor = (nr, nc)
                tentative_g = g[current] + 1  # تكلفة خطوة واحدة

                # إذا وجدنا مسار أفضل
                if neighbor not in g or tentative_g < g[neighbor]:
                    g[neighbor] = tentative_g
                    h = manhattan(neighbor, goal)
                    f = tentative_g + h
                    parent[neighbor] = current
                    heapq.heappush(pq, (f, neighbor))

    return None  # لا يوجد مسار

#def bfs_with_tracking(maze, start, goal):
    rows, cols = maze.grid
    queue = deque([start])
    visited = set([start])
    parent = {start: None}
    visited_order = []

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while queue:
        r, c = queue.popleft()
        visited_order.append((r, c))

        if (r, c) == goal:
            path = []
            cur = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return visited_order, path[::-1]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr, nc] == 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    queue.append((nr, nc))

    return visited_order, None
    visited, path = bfs_with_tracking(maze, start, goal)
    visualize_maze(maze, visited, path, start, goal)

#def dfs_with_tracking(maze, start, goal):
    rows, cols = maze.grid
    stack = [start]
    visited = set([start])
    parent = {start: None}
    visited_order = []

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while stack:
        r, c = stack.pop()
        visited_order.append((r, c))

        if (r, c) == goal:
            path = []
            cur = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return visited_order, path[::-1]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr, nc] == 1 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    parent[(nr, nc)] = (r, c)
                    stack.append((nr, nc))

    return visited_order, None
    visited, path = dfs_with_tracking(maze, start, goal)
    visualize_maze(maze, visited, path, start, goal)

#def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

#def astar_with_tracking(maze, start, goal):
    rows, cols = maze.grid
    pq = []
    heapq.heappush(pq, (0, start))

    g = {start: 0}
    parent = {start: None}
    visited_order = []

    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    while pq:
        f, current = heapq.heappop(pq)
        visited_order.append(current)
        r, c = current

        if current == goal:
            path = []
            cur = goal
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return visited_order, path[::-1]

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and maze[nr, nc] == 1:
                neighbor = (nr, nc)
                tentative_g = g[current] + 1

                if neighbor not in g or tentative_g < g[neighbor]:
                    g[neighbor] = tentative_g
                    h = manhattan(neighbor, goal)
                    f = tentative_g + h
                    parent[neighbor] = current
                    heapq.heappush(pq, (f, neighbor))

    return visited_order, None
    visited, path = astar_with_tracking(maze, start, goal)
    visualize_maze(maze, visited, path, start, goal)
