import numpy as np
import matplotlib.pyplot as plt

# ==================================================
# GRID PARAMETERS
# ==================================================

GRID_WIDTH = 80
GRID_HEIGHT = 80
CELL_SIZE = 0.5  # meters per cell

# ==================================================
# GRID CREATION
# ==================================================

def create_grid(width, height):
    """
    Create an empty 2D occupancy grid.
    0 -> free space
    1 -> obstacle
    """
    return np.zeros((width, height), dtype=int)

# ==================================================
# OBSTACLES
# ==================================================

def add_boundaries(grid):
    """Add boundary walls."""
    grid[0, :] = 1
    grid[-1, :] = 1
    grid[:, 0] = 1
    grid[:, -1] = 1


def add_manual_obstacles(grid):
    """Add static obstacles."""
    grid[3:8,5:7] = 1
    grid[11:16,5:7] = 1
    grid[19:24,5:7] = 1
    grid[27:32,5:7] = 1
    grid[35:40,5:7] = 1
    grid[43:48,5:7] = 1
    grid[51:56,5:7] = 1
    grid[59:64,5:7] = 1
    grid[67:72,5:7] = 1
    grid[75:80,5:7] = 1
    grid[5:10,10:12] = 1
    grid[15:20,10:12] = 1
    grid[25:30,10:12] = 1
    grid[35:40,10:12] = 1
    grid[45:50,10:12] = 1
    grid[55:60,10:12] = 1
    grid[65:70,10:12] = 1
    grid[75:80,10:12] = 1
    grid[1:6,15:17] = 1
    grid[9:14,15:17] = 1
    grid[17:22,15:17] = 1
    grid[25:30,15:17] = 1
    grid[33:38,15:17] = 1
    grid[41:46,15:17] = 1
    grid[49:54,15:17] = 1
    grid[57:62,15:17] = 1
    grid[3:9,20:23] = 1
    grid[12:18,20:23] = 1
    grid[21:27,20:23] = 1
    grid[30:36,20:23] = 1
    grid[39:46,20:23] = 1
    grid[49:56,20:23] = 1
    grid[60:66,20:23] = 1
    grid[69:75,20:23] = 1
    grid[20:40,30:40] = 1
    grid[25:35,28:35] = 1
    grid[27:32,27:35] = 1
    grid[27:32,26:35] = 1
    grid[5:15,30:40]  = 1
    grid[45:55,30:40]  = 1
    grid[3:8,45:47] = 1
    grid[11:16,45:47] = 1
    grid[19:24,45:47] = 1
    grid[27:32,45:47] = 1
    grid[35:40,45:47] = 1
    grid[43:48,45:47] = 1
    grid[51:56,45:47] = 1
    grid[59:64,45:47] = 1
    grid[67:72,45:47] = 1
    grid[75:80,45:47] = 1
    grid[5:10,49:51] = 1
    grid[13:18,49:51] = 1
    grid[21:26,49:51] = 1
    grid[29:34,49:51] = 1
    grid[37:42,49:51] = 1
    grid[45:50,49:51] = 1
    grid[53:58,49:51] = 1
    grid[61:66,49:51] = 1
    grid[69:74,49:51] = 1
    grid[77:80,49:51] = 1
    grid[7:12,53:55] = 1
    grid[15:20,53:55] = 1
    grid[23:28,53:55] = 1
    grid[31:36,53:55] = 1
    grid[39:44,53:55] = 1
    grid[47:52,53:55] = 1
    grid[55:60,53:55] = 1
    grid[63:68,53:55] = 1
    grid[71:76,53:55] = 1
    grid[3:8,57:59] = 1
    grid[11:16,57:59] = 1
    grid[19:24,57:59] = 1
    grid[27:32,57:59] = 1
    grid[35:40,57:59] = 1
    grid[43:48,57:59] = 1
    grid[51:56,57:59] = 1
    grid[59:64,57:59] = 1
    grid[67:72,57:59] = 1
    grid[75:80,57:59] = 1
    grid[5:10,61:63] = 1
    grid[13:18,61:63] = 1
    grid[21:26,61:63] = 1
    grid[29:34,61:63] = 1
    grid[37:42,61:63] = 1
    grid[45:50,61:63] = 1
    grid[53:58,61:63] = 1
    grid[61:66,61:63] = 1
    grid[69:74,61:63] = 1
    grid[77:80,61:63] = 1
    grid[7:12,65:67] = 1
    grid[23:28,69:71] = 1
    grid[15:20,69:71] = 1
    grid[31:36,69:71] = 1
    grid[39:44,69:71] = 1
    grid[47:52,69:71] = 1
    grid[55:60,69:71] = 1
    grid[63:68,69:71] = 1
    grid[71:76,69:71] = 1

# ==================================================
# DRONE ADDRESS LOGIC
# ==================================================

def is_flyable(grid, x, y):
    """
    Check whether a grid address is flyable for the drone.
    """
    if x < 0 or y < 0:
        return False
    if x >= grid.shape[0] or y >= grid.shape[1]:
        return False
    return grid[x, y] == 0


def get_all_flyable_addresses(grid):
    """
    Return all grid addresses where the drone can safely exist.
    """
    flyable = []
    for x in range(grid.shape[0]):
        for y in range(grid.shape[1]):
            if is_flyable(grid, x, y):
                flyable.append((x, y))
    return flyable

# ==================================================
# VISUALIZATION
# ==================================================

def visualize_flyable_addresses(grid, flyable_addresses):
    """
    Visualize grid and all flyable drone address points.
    """
    fx, fy = zip(*flyable_addresses)

    plt.figure(figsize=(10, 10))
    plt.imshow(grid.T, origin='lower', cmap='gray_r')

    # Flyable positions
    plt.scatter(fx, fy, c='green', s=8, label='Flyable Addresses')

    plt.title("Drone Flyable Address Points")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.legend()
    plt.show()

# ==================================================
# MAIN
# ==================================================

if __name__ == "__main__":

    # Create grid
    grid = create_grid(GRID_WIDTH, GRID_HEIGHT)

    # Add environment constraints
    add_boundaries(grid)
    add_manual_obstacles(grid)

    # Get all valid drone positions
    flyable_addresses = get_all_flyable_addresses(grid)

    # Visualize
    visualize_flyable_addresses(grid, flyable_addresses)

    print(f"Total flyable drone positions: {len(flyable_addresses)}")