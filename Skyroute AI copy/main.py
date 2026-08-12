from Grid2D import (
    create_grid,
    add_boundaries,
    add_manual_obstacles,
    get_all_flyable_addresses,
    is_flyable
)

from A_star_navigation import astar
import matplotlib.pyplot as plt

# ----------------------------------
# PATH VISUALIZATION FUNCTION
# ----------------------------------
def visualize_path(grid, path, visited, start, goal):
    plt.figure(figsize=(10,10))
    plt.imshow(grid.T, origin='lower', cmap='gray_r')

    #Explored (visited) nodes
    if visited:
        vx, vy = zip(*visited)
        plt.scatter(vx, vy, s=5, alpha=0.3, label='Explored (Rejected)')

    # Optimal path
    if path:
        px, py = zip(*path)
        plt.plot(px, py, linewidth=2, color='green', label='Optimal Path')

    # Start & Goal
    plt.scatter(start[0], start[1], marker='o', s=100, label='Start')
    plt.scatter(goal[0], goal[1], marker='*', s=200, label='Goal')

    plt.legend()
    plt.title("A* Search Behavior Visualization")
    plt.grid(True)
    plt.show()


# ----------------------------------
# Create environment
# ----------------------------------
grid = create_grid(80, 80)
add_boundaries(grid)
add_manual_obstacles(grid)
print("Grid created with obstacles.")

# ----------------------------------
# Define start and goal
# ----------------------------------
start = (2, 2)
goal = (70, 70)
print(f"Finding path from {start} to {goal} ...")

# ----------------------------------
# Run A* Path Planning
# ----------------------------------
path, visited = astar(grid, start, goal, is_flyable)

# ----------------------------------
# Output
# ----------------------------------
if path:
    print("Path found! Length:", len(path))
    visualize_path(grid, path, visited, start, goal)
else:
    print(" No path found!")
    if visited:
        visualize_path(grid, [], visited, start, goal)