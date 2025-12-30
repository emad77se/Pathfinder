import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
from time import sleep
from collections import deque
import heapq
from matplotlib.animation import FuncAnimation
from IPython.display import HTML



# def visualize_maze(maze, path, algorithm_name):
    # Matplotlib visualization

def bfs_with_tracking(maze, start, goal):
    rows, cols = maze.shape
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

def dfs_with_tracking(maze, start, goal):
    rows, cols = maze.shape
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

def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def astar_with_tracking(maze, start, goal):
    rows, cols = maze.shape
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

def compare_algorithms(maze, start, goal):
    # Run BFS, DFS, A*, compare visited cells, draw side-by-side
    # تشغيل الخوارزميات
    bfs_visited, bfs_path = bfs_with_tracking(maze, start, goal)
    dfs_visited, dfs_path = dfs_with_tracking(maze, start, goal)
    astar_visited, astar_path = astar_with_tracking(maze, start, goal)

    # إعداد الألوان
    cmap = mcolors.ListedColormap([
        "black",   # 0 = wall
        "white",   # 1 = path
        "cyan",    # visited
        "yellow",  # final path
        "green",   # start
        "red"      # goal
    ])

    def build_display(maze, visited, path, start, goal):
        display = maze.copy()
        sr, sc = start
        gr, gc = goal

        # البداية والهدف
        display[sr, sc] = 4
        display[gr, gc] = 5

        # visited
        for r, c in visited:
            if (r, c) not in [start, goal] and maze[r, c] == 1:
                display[r, c] = 2

        # path
        if path:
            for r, c in path:
                if (r, c) not in [start, goal]:
                    display[r, c] = 3

        return display

    # تجهيز الرسومات
    bfs_img = build_display(maze, bfs_visited, bfs_path, start, goal)
    dfs_img = build_display(maze, dfs_visited, dfs_path, start, goal)
    astar_img = build_display(maze, astar_visited, astar_path, start, goal)

    # الرسم جنب بعض
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    axes[0].imshow(bfs_img, cmap=cmap)
    axes[0].set_title(f"BFS\nVisited: {len(bfs_visited)}")

    axes[1].imshow(dfs_img, cmap=cmap)
    axes[1].set_title(f"DFS\nVisited: {len(dfs_visited)}")

    axes[2].imshow(astar_img, cmap=cmap)
    axes[2].set_title(f"A*\nVisited: {len(astar_visited)}")

    for ax in axes:
        ax.axis("off")

    plt.tight_layout()
    plt.show()

maze = np.array([
    [1,1,0,1],
    [0,1,1,1],
    [1,0,1,0],
    [1,1,1,1]
])

start = (0,0)
goal = (3,3)

compare_algorithms(maze, start, goal)

