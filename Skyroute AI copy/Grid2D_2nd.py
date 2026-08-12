import numpy as np
import matplotlib.pyplot as plt
import random

# ==================================================
# GRID PARAMETERS
# ==================================================

GRID_WIDTH = 100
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

    # vertical obstacle lines
    for x in range(3, 80, 8):
        grid[x:x+5, 5:7] = 1
        grid[x:x+5, 45:47] = 1

    # central blocks
    grid[20:40,30:40] = 1
    grid[5:15,30:40]  = 1
    grid[45:55,30:40] = 1

    # large top block
    grid[3:23,80:100] = 1


# ==================================================
# 5x5 OBJECTS WITH SPACING
# ==================================================

def add_5x5_objects(grid,
                    start_x=10,
                    start_y=80,
                    obj_size=5,
                    spacing=5,
                    region_width=60,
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
# NEW OBSTACLES
# ==================================================

def add_large_buildings(grid):
    """Large no-fly zones."""
    grid[60:90, 10:25] = 1
    grid[65:95, 55:75] = 1
    grid[10:25, 60:75] = 1


def add_barrier_walls(grid):
    """Create maze-like navigation paths."""
    grid[40:42, 0:60] = 1
    grid[70:72, 40:120] = 1
    grid[20:22, 60:120] = 1


def add_random_clutter(grid, count=150):
    """Random small obstacles like trees/poles."""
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

    plt.figure(figsize=(10,10))
    plt.imshow(grid.T, origin='lower', cmap='gray_r')
    plt.scatter(fx, fy, s=6, label="Flyable")

    plt.title("Dense Drone Navigation Environment")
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
    add_large_buildings(grid)
    add_barrier_walls(grid)
    add_random_clutter(grid)

    flyable = get_all_flyable_addresses(grid)

    visualize(grid, flyable)

    print("Total flyable positions:", len(flyable))