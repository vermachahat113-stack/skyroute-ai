import json
import numpy as np

# ================= LOAD ORIGINAL 2D GRID =================
with open("Skyroute AI copy/voxelGrid (1).json") as f:
    data = json.load(f)

grid2d = np.array(data["grid"])

width = data["width"]
depth = data["depth"]
cellSize = data["cellSize"]
origin = data["origin"]

print("Original 2D Grid Shape:", grid2d.shape)

# ================= 3D PARAMETERS =================
HEIGHT = 8   # vertical voxel layers

# create empty 3D grid
grid3d = np.zeros((width, HEIGHT, depth), dtype=int)

# ================= BUILDING EXTRUSION =================
for x in range(width):
    for z in range(depth):

        if grid2d[x][z] == 1:

            # lower building body occupied
            for y in range(0, 3):
                grid3d[x][y][z] = 1

# ================= SAVE NEW FILE =================
new_data = {
    "cellSize": cellSize,
    "width": width,
    "height": HEIGHT,
    "depth": depth,
    "origin": origin,
    "grid": grid3d.tolist()
}

with open("voxelGrid_3D.json", "w") as f:
    json.dump(new_data, f)

print("✅ voxelGrid_3D.json created")
print("New 3D Shape:", grid3d.shape)