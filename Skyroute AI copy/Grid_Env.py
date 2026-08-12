import numpy as np
import matplotlib.pyplot as plt

# --------------------------------------------------
# Grid Initialization
# --------------------------------------------------

# Define the size of the grid (X, Y)
grid_size = (20, 20)

# Create a 2D grid initialized with zeros (free space)
grid = np.zeros(grid_size)

# --------------------------------------------------
# Obstacle Definition
# --------------------------------------------------

# Create a rectangular obstacle by marking cells as occupied (1)
grid[5:7, 5:10] = 1

# Create a single-cell obstacle
grid[4, 4] = 1

# --------------------------------------------------
# Visualization
# --------------------------------------------------

# Create a figure for visualization
plt.figure(figsize=(6, 6))

# Display the occupancy grid
# - grid.T is used to align array indexing with Cartesian coordinates
# - origin='lower' sets (0,0) at the bottom-left corner
# - cmap='gray_r' shows obstacles as dark and free space as light
plt.imshow(grid.T, origin='lower', cmap='gray_r')

# Add title and axis labels
plt.title('2D Occupancy Grid Map')
plt.xlabel('X')
plt.ylabel('Y')

# Enable grid lines for better cell visibility
plt.grid(True)

# Set tick marks for each grid cell
plt.xticks(range(0, grid_size[0] + 1, 1))
plt.yticks(range(0, grid_size[1] + 1, 1))

# Display the plot
plt.show()