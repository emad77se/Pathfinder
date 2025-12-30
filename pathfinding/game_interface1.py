import matplotlib.pyplot as plt

def compare_algorithms(maze, start, goal):
    from pathfinding import bfs_with_tracking, dfs_with_tracking, astar_with_tracking

    bfs_v, bfs_p = bfs_with_tracking(maze, start, goal)
    dfs_v, dfs_p = dfs_with_tracking(maze, start, goal)
    astar_v, astar_p = astar_with_tracking(maze, start, goal)

    fig, axs = plt.subplots(1, 3, figsize=(15, 5))
    fig.suptitle("Comparison of BFS, DFS, and A* Algorithms", fontsize=16)

    # BFS subplot
    axs[0].imshow(maze, cmap="gray_r")
    if bfs_p:
        xs = [p[1] for p in bfs_p]
        ys = [p[0] for p in bfs_p]
        axs[0].plot(xs, ys, color="blue", linewidth=2, label="Path")
    axs[0].set_title(f"BFS\nVisited: {len(bfs_v)} | Path: {len(bfs_p) if bfs_p else 'None'}")
    axs[0].grid(False)
    axs[0].axis("off")

    # DFS subplot
    axs[1].imshow(maze, cmap="gray_r")
    if dfs_p:
        xs = [p[1] for p in dfs_p]
        ys = [p[0] for p in dfs_p]
        axs[1].plot(xs, ys, color="green", linewidth=2, label="Path")
    axs[1].set_title(f"DFS\nVisited: {len(dfs_v)} | Path: {len(dfs_p) if dfs_p else 'None'}")
    axs[1].grid(False)
    axs[1].axis("off")

    # A* subplot
    axs[2].imshow(maze, cmap="gray_r")
    if astar_p:
        xs = [p[1] for p in astar_p]
        ys = [p[0] for p in astar_p]
        axs[2].plot(xs, ys, color="red", linewidth=2, label="Path")
    axs[2].set_title(f"A*\nVisited: {len(astar_v)} | Path: {len(astar_p) if astar_p else 'None'}")
    axs[2].grid(False)
    axs[2].axis("off")

    plt.tight_layout()
    plt.show(block=True)