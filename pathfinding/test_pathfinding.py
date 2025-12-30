import numpy as np
from game_interface import bfs_with_tracking, dfs_with_tracking, astar_with_tracking

# Helper function
def run_all(maze, start, goal):
    bfs_v, bfs_p = bfs_with_tracking(maze, start, goal)
    dfs_v, dfs_p = dfs_with_tracking(maze, start, goal)
    astar_v, astar_p = astar_with_tracking(maze, start, goal)
    return (bfs_v, bfs_p), (dfs_v, dfs_p), (astar_v, astar_p)


# ---------------------------------------------------------
# 1) SIMPLE MAZE TEST
# ---------------------------------------------------------
def test_simple_maze():
    maze = np.array([
        [1,1,1,1,1],
        [1,0,0,0,1],
        [1,1,1,0,1],
        [1,0,1,1,1],
        [1,1,1,0,1]
    ])

    start = (0,0)
    goal = (4,4)

    (bfs_v, bfs_p), (dfs_v, dfs_p), (astar_v, astar_p) = run_all(maze, start, goal)

    assert bfs_p is not None
    assert astar_p is not None
    assert len(bfs_p) == len(astar_p)   # BFS = A*
    assert len(dfs_p) >= len(bfs_p)     # DFS may be longer


# ---------------------------------------------------------
# 2) COMPLEX MAZE TEST (20x20)
# ---------------------------------------------------------
def test_complex_maze():
    np.random.seed(0)
    maze = np.random.choice([0,1], size=(20,20), p=[0.3,0.7])

    start = (0,0)
    goal = (19,19)
    maze[start] = 1
    maze[goal] = 1

    (bfs_v, bfs_p), (dfs_v, dfs_p), (astar_v, astar_p) = run_all(maze, start, goal)

    # A* should visit fewer nodes than BFS
    assert len(astar_v) <= len(bfs_v)

    # DFS usually visits more nodes
    assert len(dfs_v) >= len(bfs_v)


# ---------------------------------------------------------
# 3) NO PATH TEST
# ---------------------------------------------------------
def test_no_path():
    maze = np.array([
        [1,0,0],
        [0,0,0],
        [0,0,1]
    ])

    start = (0,0)
    goal = (2,2)

    (bfs_v, bfs_p), (dfs_v, dfs_p), (astar_v, astar_p) = run_all(maze, start, goal)

    assert bfs_p is None
    assert dfs_p is None
    assert astar_p is None


# ---------------------------------------------------------
# 4) SINGLE PATH TEST
# ---------------------------------------------------------
def test_single_path():
    maze = np.array([
        [1,0,0,0,0],
        [1,1,1,1,1],
        [0,0,0,0,1],
        [0,0,0,0,1],
        [1,1,1,1,1]
    ])

    start = (0,0)
    goal = (4,4)

    (bfs_v, bfs_p), (dfs_v, dfs_p), (astar_v, astar_p) = run_all(maze, start, goal)

    assert bfs_p is not None
    assert dfs_p is not None
    assert astar_p is not None

    # All algorithms must find the same path length
    assert len(bfs_p) == len(dfs_p) == len(astar_p)


# ---------------------------------------------------------
# 5) PERFORMANCE TEST
# ---------------------------------------------------------
def test_performance():
    maze = np.ones((50,50), dtype=int)
    start = (0,0)
    goal = (49,49)

    (bfs_v, bfs_p), (dfs_v, dfs_p), (astar_v, astar_p) = run_all(maze, start, goal)

    # A* should be fastest (fewest visited)
    assert len(astar_v) <= len(bfs_v)

    # DFS should be worst
    assert len(dfs_v) >= len(bfs_v)


# ---------------------------------------------------------
# 6) CORRECTNESS OF PATH (BFS = SHORTEST)
# ---------------------------------------------------------
def test_bfs_shortest():
    maze = np.ones((10,10), dtype=int)
    start = (0,0)
    goal = (9,9)

    (bfs_v, bfs_p), (_, _), (astar_v, astar_p) = run_all(maze, start, goal)

    assert len(bfs_p) == len(astar_p)


# ---------------------------------------------------------
# 7) VISITED COUNT LOGIC
# ---------------------------------------------------------
def test_visited_counts():
    maze = np.ones((10,10), dtype=int)
    start = (0,0)
    goal = (9,9)

    (bfs_v, _), (dfs_v, _), (astar_v, _) = run_all(maze, start, goal)

    assert len(astar_v) <= len(bfs_v)
    assert len(dfs_v) >= len(bfs_v)