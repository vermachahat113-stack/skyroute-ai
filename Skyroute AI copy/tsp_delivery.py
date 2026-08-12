import json
import numpy as np
import joblib
from itertools import permutations

# import A* from your file
from astar_3D_test import astar_3d

# -------------------------
# LOAD GRID + MODEL
# -------------------------
with open("Skyroute AI copy/voxelGrid.json") as f:
    grid = np.array(json.load(f)["grid"])

model = joblib.load("Skyroute AI copy/rf_model.pkl")

# -------------------------
# DEFINE POINTS
# -------------------------
start = (1, 1, 1)

waypoints = [
    (5, 2, 6),
    (10, 3, 12),
    (15, 2, 18)
]

goal = (20, 3, 20)

# -------------------------
# FUNCTION: ML TIME
# -------------------------
def predict_time(p1, p2, path_length):

    obstacle_count = np.sum(grid == 1)

    features = [[
        p1[0], p1[1],
        p2[0], p2[1],
        obstacle_count,
        5,                                # nofly_area
        np.random.uniform(0, 10),          # wind
        100,                               # battery_capacity
        path_length,
        path_length * 0.2,
        np.random.uniform(0, 1)            # noise
    ]]

    return model.predict(features)[0]

# -------------------------
# FIND BEST ROUTE
# -------------------------
best_time = float('inf')
best_path = None
best_order = None

for perm in permutations(waypoints):

    points = [start] + list(perm) + [goal]

    total_time = 0
    full_path = []
    valid = True

    for i in range(len(points) - 1):
        p1 = points[i]
        p2 = points[i + 1]

        path, _ = astar_3d(grid, p1, p2)

        if path is None:
            valid = False
            break

        # avoid duplicate joining
        if len(full_path) > 0:
            full_path.extend(path[1:])
        else:
            full_path.extend(path)

        # ML prediction
        time = predict_time(p1, p2, len(path))
        total_time += time

    if valid and total_time < best_time:
        best_time = total_time
        best_path = full_path
        best_order = points

# -------------------------
# OUTPUT
# -------------------------
if best_path:
    print("✅ Best Route Found!")
    print("Order:", best_order)
    print("Total Time:", best_time)
    print("Path Length:", len(best_path))

    # save for Unity
    output = {
        "path": [{"x": p[0], "y": p[1], "z": p[2]} for p in best_path],
        "predicted_time": float(best_time)
    }

    with open("final_output.json", "w") as f:
        json.dump(output, f, indent=4)

    print("✅ Saved final_output.json for Unity")

else:
    print("❌ No valid route found")