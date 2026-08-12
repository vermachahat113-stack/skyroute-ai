import numpy as np
import matplotlib.pyplot as plt
import random

# ==================================================
# GRID PARAMETERS
# ==================================================

GRID_WIDTH = 400
GRID_HEIGHT = 500

# ==================================================
# GRID CREATION
# ==================================================

def create_grid(width, height):
    return np.zeros((width, height), dtype=int)

# ==================================================
# BASIC OBSTACLES
# ==================================================

def add_boundaries(grid):
    grid[0, :] = 1
    grid[-1, :] = 1
    grid[:, 0] = 1
    grid[:, -1] = 1


def add_manual_obstacles(grid):
    """Repeated vertical barriers."""
    for x in range(5, 350, 18):
        grid[x:x+8, 20:24] = 1
        grid[x:x+8, 120:124] = 1
        grid[x:x+8, 260:264] = 1


# ==================================================
# 5x5 OBJECTS WITH SPACING
# ==================================================

def add_5x5_objects(grid,
                    start_x=20,
                    start_y=40,
                    obj_size=5,
                    spacing=6,
                    region_width=350,
                    region_height=150):

    step = obj_size + spacing

    for x in range(start_x,
                   min(start_x + region_width, grid.shape[0] - obj_size),
                   step):
        for y in range(start_y,
                       min(start_y + region_height, grid.shape[1] - obj_size),
                       step):
            grid[x:x+obj_size, y:y+obj_size] = 1


# ==================================================
# RECTANGULAR BUILDINGS (SCALED FOR LARGE MAP)
# ==================================================

def add_rectangular_objects(grid):
    rectangles = [
        (40, 60, 60, 40),
        (120, 80, 70, 50),
        (200, 40, 90, 60),
        (300, 70, 60, 50),

        (60, 250, 80, 40),
        (180, 260, 100, 60),
        (300, 260, 70, 45),

        (100, 380, 120, 60),
        (260, 380, 90, 50),
    ]

    for x, y, w, h in rectangles:
        grid[x:x+w, y:y+h] = 1


# ==================================================
# INDUSTRIAL ZONES (LARGE BLOCKS)
# ==================================================

def add_industrial_zones(grid):
    grid[350:480, 40:180] = 1
    grid[20:120, 330:480] = 1
    grid[220:360, 180:300] = 1


# ==================================================
# LONG BARRIER WALLS
# ==================================================

def add_barrier_walls(grid):
    grid[150:155, 0:300] = 1
    grid[260:265, 120:500] = 1
    grid[80:300, 340:345] = 1


# ==================================================
# WIDE ROADS / FLIGHT LANES
# ==================================================

def add_navigation_lanes(grid):
    grid[240:250, :] = 0      # central horizontal lane
    grid[:, 200:210] = 0      # vertical lane
    grid[100:110, :] = 0
    grid[:, 60:70] = 0


# ==================================================
# RANDOM SMALL OBSTACLES
# ==================================================

def add_random_clutter(grid, count=1200):
    for _ in range(count):
        x = random.randint(1, grid.shape[0]-4)
        y = random.randint(1, grid.shape[1]-4)
        grid[x:x+2, y:y+2] = 1


# ==================================================
# DRONE ADDRESS LOGIC
# ==================================================

def is_flyable(grid, x, y):
    if x < 0 or y < 0:
        return False
    if x >= grid.shape[0] or y >= grid.shape[1]:
        return False
    return grid[x, y] == 0


def get_all_flyable_addresses(grid):
    flyable = []
    for x in range(grid.shape[0]):
        for y in range(grid.shape[1]):
            if is_flyable(grid, x, y):
                flyable.append((x, y))
    return flyable


# ==================================================
# VISUALIZATION
# ==================================================

def visualize(grid, flyable):
    if flyable:
        fx, fy = zip(*flyable)
    else:
        fx, fy = [], []

    plt.figure(figsize=(14,10))
    plt.imshow(grid.T, origin='lower', cmap='gray_r')
    plt.scatter(fx, fy, s=1)

    plt.title("Large-Scale Drone Navigation Environment (400x500)")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(False)
    plt.show()


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    grid = create_grid(GRID_WIDTH, GRID_HEIGHT)

    add_boundaries(grid)
    add_manual_obstacles(grid)
    add_5x5_objects(grid)

    add_rectangular_objects(grid)
    add_industrial_zones(grid)
    add_barrier_walls(grid)
    add_navigation_lanes(grid)
    add_random_clutter(grid)

    flyable = get_all_flyable_addresses(grid)

    visualize(grid, flyable)

    print("Total flyable positions:", len(flyable))