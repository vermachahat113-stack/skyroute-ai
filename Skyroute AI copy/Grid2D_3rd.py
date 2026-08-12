import numpy as np
import matplotlib.pyplot as plt
import random

# ==================================================
# GRID PARAMETERS
# ==================================================

GRID_WIDTH = 200
GRID_HEIGHT = 120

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
    for x in range(5, 180, 12):
        grid[x:x+6, 8:10] = 1
        grid[x:x+6, 50:52] = 1


# ==================================================
# 5x5 OBJECTS WITH SPACING
# ==================================================

def add_5x5_objects(grid,
                    start_x=10,
                    start_y=80,
                    obj_size=5,
                    spacing=5,
                    region_width=150,
                    region_height=30):

    step = obj_size + spacing

    for x in range(start_x,
                   min(start_x + region_width, grid.shape[0] - obj_size),
                   step):
        for y in range(start_y,
                       min(start_y + region_height, grid.shape[1] - obj_size),
                       step):
            grid[x:x+obj_size, y:y+obj_size] = 1


# ==================================================
# NEW RECTANGULAR OBJECTS
# ==================================================

def add_rectangular_objects(grid):
    """
    Add various rectangle obstacles.
    """

    rectangles = [
        (20, 15, 20, 10),
        (60, 10, 30, 15),
        (120, 20, 25, 12),
        (160, 5, 30, 18),

        (30, 60, 40, 20),
        (100, 70, 35, 15),
        (150, 60, 30, 20),

        (20, 95, 50, 15),
        (100, 95, 60, 15),
    ]

    for x, y, w, h in rectangles:
        grid[x:x+w, y:y+h] = 1


# ==================================================
# BARRIER WALLS
# ==================================================

def add_barrier_walls(grid):
    grid[40:42, 0:90] = 1
    grid[90:92, 30:120] = 1
    grid[140:142, 0:80] = 1


# ==================================================
# RANDOM SMALL OBSTACLES
# ==================================================

def add_random_clutter(grid, count=250):
    for _ in range(count):
        x = random.randint(1, grid.shape[0]-3)
        y = random.randint(1, grid.shape[1]-3)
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

    plt.figure(figsize=(12,8))
    plt.imshow(grid.T, origin='lower', cmap='gray_r')
    plt.scatter(fx, fy, s=4, label="Flyable")

    plt.title("200x120 Drone Environment with Rectangular Obstacles")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    plt.grid(True)
    plt.show()


# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    grid = create_grid(GRID_WIDTH, GRID_HEIGHT)

    add_boundaries(grid)
    add_manual_obstacles(grid)
    add_5x5_objects(grid)

    # NEW additions
    add_rectangular_objects(grid)
    add_barrier_walls(grid)
    add_random_clutter(grid)

    flyable = get_all_flyable_addresses(grid)

    visualize(grid, flyable)

    print("Total flyable positions:", len(flyable))