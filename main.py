from Grid2D import (
    create_grid,
    add_boundaries,
    add_manual_obstacles,
    get_all_flyable_addresses
)

from Movement import build_navigation_graph

# ----------------------------------
# Create environment
# ----------------------------------

grid = create_grid(80, 80)
add_boundaries(grid)
add_manual_obstacles(grid)

# ----------------------------------
# Get flyable nodes
# ----------------------------------

flyable = get_all_flyable_addresses(grid)

# ----------------------------------
# Build navigation graph
# ----------------------------------

graph = build_navigation_graph(grid, flyable)

# ----------------------------------
# Output
# ----------------------------------

print("Total nodes:", len(graph))