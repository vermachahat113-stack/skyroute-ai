import numpy as np
import matplotlib.pyplot as plt
import random

GRID_WIDTH = 80
GRID_HEIGHT = 80

# ==================================================
# GRID CREATION
# ==================================================

def create_grid(width, height):
    return np.zeros((height, width), dtype=int)

# ==================================================
# BASIC OBSTACLES (Phase 1 style)
# ==================================================

def add_boundaries(grid):
    grid[0, :] = 1
    grid[-1, :] = 1
    grid[:, 0] = 1
    grid[:, -1] = 1


def add_manual_obstacles(grid):
    # (shortened example — keep your partner’s obstacle code here)
    grid[20:40, 30:40] = 1
    grid[45:55, 30:40] = 1

# ==================================================
# 🆕 PHASE 2 INTELLIGENCE LAYERS
# ==================================================

# 1️⃣ No-Fly Zones (value = 2)
def add_no_fly_zones(grid):
    grid[10:20, 60:70] = 2
    grid[50:60, 10:20] = 2

# 2️⃣ Scattered Random Obstacles
def add_scattered_obstacles(grid, count=150):
    for _ in range(count):
        x = random.randint(1, GRID_HEIGHT-2)
        y = random.randint(1, GRID_WIDTH-2)
        if grid[x, y] == 0:
            grid[x, y] = 1

# 3️⃣ Energy Cost Map
def create_energy_map(grid):
    energy = np.ones_like(grid)
    energy[30:50, 50:70] = 5   # high energy zone
    energy[5:25, 25:35] = 3
    return energy

# 4️⃣ Wind Map (directional influence)
def create_wind_map():
    wind_map = {}
    for x in range(25, 45):
        for y in range(10, 30):
            wind_map[(x, y)] = (1, 0)  # wind to right
    return wind_map

# 5️⃣ Multiple Delivery Goals
def define_goals():
    return [(75, 75), (5, 70), (70, 5)]

# ==================================================
# FLYABLE CHECK
# ==================================================

def is_flyable(grid, x, y):
    if x < 0 or y < 0:
        return False
    if x >= grid.shape[0] or y >= grid.shape[1]:
        return False
    return grid[x, y] == 0   # avoids 1 and 2

# ==================================================
# VISUALIZATION
# ==================================================

def visualize(grid, goals):
    plt.figure(figsize=(10,10))
    plt.imshow(grid.T, origin='lower', cmap='gray_r')

    gx, gy = zip(*goals)
    plt.scatter(gx, gy, marker='*', s=200, label='Delivery Goals')

    plt.title("Phase 2 Intelligent Drone Environment")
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

    # Phase 2 layers
    add_no_fly_zones(grid)
    add_scattered_obstacles(grid)

    energy_map = create_energy_map(grid)
    wind_map = create_wind_map()
    goals = define_goals()

    visualize(grid, goals)

    print("Phase 2 Environment Ready")
    print("Energy map, wind map, and goals created.")