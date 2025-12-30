from maze_generator import Maze
from animation import animate_three_algorithms

def main():
    maze = Maze(20, 20)
    maze.generate_random()

    start = (0, 0)
    goal = (19, 19)

    # عرض الأنيميشن فقط
    
    animate_three_algorithms(maze.grid, start, goal, delay=0.25)
    
if __name__ == "__main__":
    main()