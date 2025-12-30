import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np
from time import sleep
from collections import deque
import heapq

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

def animate_three_algorithms(maze, start, goal, delay=0.1):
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

    # تجهيز 3 نسخ من المتاهة
    bfs_display = maze.copy()
    dfs_display = maze.copy()
    astar_display = maze.copy()

    sr, sc = start
    gr, gc = goal

    # وضع البداية والهدف
    for disp in [bfs_display, dfs_display, astar_display]:
        disp[sr, sc] = 4
        disp[gr, gc] = 5

    # تجهيز الرسم
    plt.ion()
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    bfs_img = axes[0].imshow(bfs_display, cmap=cmap)
    dfs_img = axes[1].imshow(dfs_display, cmap=cmap)
    astar_img = axes[2].imshow(astar_display, cmap=cmap)

    axes[0].set_title("BFS")
    axes[1].set_title("DFS")
    axes[2].set_title("A*")

    for ax in axes:
        ax.axis("off")

    # عدد الخطوات لكل خوارزمية
    max_steps = max(len(bfs_visited), len(dfs_visited), len(astar_visited))

    # التحريك خطوة بخطوة
    for i in range(max_steps):
        if i < len(bfs_visited):
            r, c = bfs_visited[i]
            if (r, c) not in [start, goal] and maze[r, c] == 1:
                bfs_display[r, c] = 2
                bfs_img.set_data(bfs_display)

        if i < len(dfs_visited):
            r, c = dfs_visited[i]
            if (r, c) not in [start, goal] and maze[r, c] == 1:
                dfs_display[r, c] = 2
                dfs_img.set_data(dfs_display)

        if i < len(astar_visited):
            r, c = astar_visited[i]
            if (r, c) not in [start, goal] and maze[r, c] == 1:
                astar_display[r, c] = 2
                astar_img.set_data(astar_display)

        plt.pause(delay)

    # رسم المسارات النهائية
    for r, c in bfs_path:
        if (r, c) not in [start, goal]:
            bfs_display[r, c] = 3
            bfs_img.set_data(bfs_display)
            plt.pause(delay)

    for r, c in dfs_path:
        if (r, c) not in [start, goal]:
            dfs_display[r, c] = 3
            dfs_img.set_data(dfs_display)
            plt.pause(delay)

    for r, c in astar_path:
        if (r, c) not in [start, goal]:
            astar_display[r, c] = 3
            astar_img.set_data(astar_display)
            plt.pause(delay)

    plt.ioff()
    plt.show()
maze = np.array([
    [1,1,0,1],
    [0,1,1,1],
    [1,0,1,0],
    [1,1,1,1]
])

start = (0,0)
goal = (3,3)

animate_three_algorithms(maze, start, goal, delay=0.05)