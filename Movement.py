from Grid2D import is_flyable

# 8-connected movement (including diagonals)
MOVES_8 = [
    (1, 0), (-1, 0), (0, 1), (0, -1),
    (1, 1), (1, -1), (-1, 1), (-1, -1)
]

def get_neighbors(grid, x, y):
    """
    Get all valid neighboring cells for a given grid address.

    Diagonal movement is allowed only if both adjacent
    cardinal cells are free (no corner cutting).
    """
    neighbors = []

    for dx, dy in MOVES_8:
        nx, ny = x + dx, y + dy

        # Check if target cell is flyable
        if not is_flyable(grid, nx, ny):
            continue

        # Diagonal movement constraint
        if dx != 0 and dy != 0:
            if not (is_flyable(grid, x + dx, y) and
                    is_flyable(grid, x, y + dy)):
                continue

        neighbors.append((nx, ny))

    return neighbors


def build_navigation_graph(grid, flyable_addresses):
    """
    Build a navigation graph where:
    - nodes are flyable grid addresses
    - edges represent valid movements
    """
    graph = {}

    for (x, y) in flyable_addresses:
        graph[(x, y)] = get_neighbors(grid, x, y)

    return graph