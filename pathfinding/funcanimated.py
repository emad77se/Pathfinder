import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from matplotlib.animation import FuncAnimation
from IPython.display import HTML, display 
import numpy as np

def animate_algorithm(maze, visited, path, start, goal, title):
    cmap = mcolors.ListedColormap([
        "black", "white", "cyan", "yellow", "green", "red"
    ])

    display = maze.copy()
    sr, sc = start
    gr, gc = goal

    display[sr, sc] = 4
    display[gr, gc] = 5

    fig, ax = plt.subplots(figsize=(5, 5))
    img = ax.imshow(display, cmap=cmap)
    ax.set_title(title)
    ax.axis("off")

    max_steps = len(visited) + len(path)

    def update(frame):
        if frame < len(visited):
            r, c = visited[frame]
            if maze[r, c] == 1:
                display[r, c] = 2
        else:
            idx = frame - len(visited)
            if idx < len(path):
                r, c = path[idx]
                if maze[r, c] == 1:
                    display[r, c] = 3

        img.set_data(display)
        return [img]

    anim = FuncAnimation(fig, update, frames=max_steps, interval=80)
    plt.close(fig)
    return HTML(anim.to_jshtml())


def compare_algorithms_animation(maze, start, goal, bfs, dfs, astar):
    bfs_v, bfs_p = bfs(maze, start, goal)
    dfs_v, dfs_p = dfs(maze, start, goal)
    astar_v, astar_p = astar(maze, start, goal)

    print("BFS Animation:")
    display(animate_algorithm(maze, bfs_v, bfs_p, start, goal, "BFS"))

    print("DFS Animation:")
    display(animate_algorithm(maze, dfs_v, dfs_p, start, goal, "DFS"))

    print("A* Animation:")
    display(animate_algorithm(maze, astar_v, astar_p, start, goal, "A*"))