import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import matplotlib.patches as mpatches

# =========================
# GRID SETTINGS
# =========================
GRID_WIDTH = 200
GRID_HEIGHT = 200
CELL_SIZE = 0.5

# Legend values
# 0 = road / open space (flyable)
# 1 = buildings (no fly)
# 2 = park (flyable)
# 3 = water (restricted low altitude)
# 4 = dynamic movement zone
# 5 = drone air corridor (preferred)
# 6 = restricted airspace

grid = np.zeros((GRID_HEIGHT, GRID_WIDTH), dtype=int)

SHIFT = 80   # shift buildings toward right side

def place(r1, r2, c1, c2):
    """Place building block shifted right."""
    if c2 + SHIFT < GRID_WIDTH:
        grid[r1:r2, c1+SHIFT:c2+SHIFT] = 1

# =========================
# BUILDINGS / STATIC OBSTACLES
# =========================
for r in range(3, 80, 8):
    place(r, r+5, 5, 7)

for r in range(5, 80, 10):
    place(r, r+5, 10, 12)

for r in range(1, 65, 8):
    place(r, r+5, 15, 17)

for r in range(3, 75, 9):
    place(r, r+6, 20, 23)

place(20, 40, 30, 40)
place(5, 15, 30, 40)
place(45, 55, 30, 40)

for r in range(3, 80, 8):
    place(r, r+5, 45, 47)

for r in range(5, 80, 8):
    place(r, r+5, 49, 51)

# scattered houses
for r in range(10, 70, 12):
    for c in range(85, 180, 18):
        grid[r:r+3, c:c+3] = 1

# parking structures & barriers
grid[10:18, 120:135] = 1
grid[55:65, 150:170] = 1

# alley blockades
grid[22:24, 110:130] = 1
grid[50:52, 95:115] = 1

# =========================
# LARGE RECTANGULAR STRUCTURES
# =========================
rectangles = [
    (10, 30, 60, 75),
    (45, 70, 70, 95),
    (70, 95, 40, 65),
    (85, 110, 120, 150),
    (120, 145, 85, 115),
    (140, 165, 140, 180),
]

for r1, r2, c1, c2 in rectangles:
    grid[r1:r2, c1:c2] = 1

# =========================
# MEDIUM RESIDENTIAL BLOCKS
# =========================
for r in range(90, 170, 20):
    for c in range(10, 60, 15):
        grid[r:r+8, c:c+12] = 1

# =========================
# LONG BARRIERS
# =========================
grid[25:28, 0:80] = 1
grid[160:163, 50:200] = 1
grid[:, 180:183] = 1

# =========================
# ROADS & STREET GRID
# =========================
grid[38:42, :] = 0           # central road
grid[:, 100:104] = 0         # vertical road

for col in range(80, 180, 15):
    grid[:, col:col+2] = 0

for row in range(0, GRID_HEIGHT, 15):
    grid[row:row+2, :] = 0

# =========================
# PARK & WATER
# =========================
grid[30:50, 90:120] = 2      # central park
grid[5:20, 140:170] = 3      # pond

# =========================
# DYNAMIC MOVEMENT ZONES
# =========================
grid[32:48, 95:115] = 4      # plaza
grid[36:44, :] = 4           # traffic zone

# =========================
# DRONE AIR CORRIDORS
# =========================
grid[20:24, :] = 5
grid[:, 60:64] = 5
grid[30:50, 120:124] = 5

# =========================
# RESTRICTED AIRSPACE
# =========================
grid[5:20, 135:175] = 6
grid[60:75, 110:140] = 6

# =========================
# DRONE FLYABLE MASK
# =========================
flyable_mask = np.isin(grid, [0, 2, 4, 5])
print("Total Flyable Cells:", np.sum(flyable_mask))

# =========================
# CUSTOM COLOR MAP
# =========================
cmap = ListedColormap([
    "lightgrey",   # 0 road
    "black",       # 1 buildings
    "green",       # 2 park
    "blue",        # 3 water
    "orange",      # 4 dynamic
    "cyan",        # 5 corridor
    "red"          # 6 restricted
])

# =========================
# VISUALIZE MAP
# =========================
plt.figure(figsize=(14,6))
plt.imshow(grid, cmap=cmap, origin='lower')
plt.title("Drone Navigation Neighbourhood Map")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")

legend_items = [
    mpatches.Patch(color="lightgrey", label="Road (Flyable)"),
    mpatches.Patch(color="black", label="Buildings (No Fly)"),
    mpatches.Patch(color="green", label="Park"),
    mpatches.Patch(color="blue", label="Water"),
    mpatches.Patch(color="orange", label="Dynamic Zone"),
    mpatches.Patch(color="cyan", label="Drone Corridor"),
    mpatches.Patch(color="red", label="Restricted Airspace"),
]

plt.legend(handles=legend_items, bbox_to_anchor=(1.02, 1), loc="upper left")
plt.tight_layout()
plt.show()