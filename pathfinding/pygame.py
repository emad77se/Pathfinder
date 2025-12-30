import pygame
import time

CELL_SIZE = 25
WALL_COLOR = (0, 0, 0)
PATH_COLOR = (255, 255, 255)
VISITED_COLOR = (0, 200, 255)
FINAL_PATH_COLOR = (255, 255, 0)
START_COLOR = (0, 255, 0)
GOAL_COLOR = (255, 0, 0)

def pygame_visualize(maze, visited, path, start, goal):
    pygame.init()
    rows, cols = maze.shape
    screen = pygame.display.set_mode((cols * CELL_SIZE, rows * CELL_SIZE))
    pygame.display.set_caption("Pathfinding Visualization")

    def draw_grid():
        for r in range(rows):
            for c in range(cols):
                color = WALL_COLOR if maze[r, c] == 0 else PATH_COLOR
                pygame.draw.rect(screen, color, (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        pygame.draw.rect(screen, START_COLOR, (start[1]*CELL_SIZE, start[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        pygame.draw.rect(screen, GOAL_COLOR, (goal[1]*CELL_SIZE, goal[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))

    running = True
    step = 0

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw_grid()

        # رسم visited
        if step < len(visited):
            r, c = visited[step]
            pygame.draw.rect(screen, VISITED_COLOR, (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        else:
            # رسم المسار النهائي
            idx = step - len(visited)
            if idx < len(path):
                r, c = path[idx]
                pygame.draw.rect(screen, FINAL_PATH_COLOR, (c*CELL_SIZE, r*CELL_SIZE, CELL_SIZE, CELL_SIZE))

        pygame.display.update()
        step += 1
        time.sleep(0.03)

        if step > len(visited) + len(path):
            time.sleep(1)
            running = False

    pygame.quit()