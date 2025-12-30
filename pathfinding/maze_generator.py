import numpy as np

class Maze:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = np.zeros((height, width), dtype=int)

    def generate_random(self):
        self.grid = np.random.choice([0, 1], size=(self.height, self.width), p=[0.3, 0.7])

    def load_from_file(self, filename):
        self.grid = np.loadtxt(filename, dtype=int)