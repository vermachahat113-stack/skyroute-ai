import json
import numpy as np
import heapq
import math
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import joblib
from collections import deque

# ================= LOAD 3D VOXEL GRID =================
with open("Skyroute AI copy/voxelGrid_3D.json") as f:
    data = json.load(f)

grid = np.array(data["grid"])

WIDTH = data["width"]
HEIGHT = data["height"]
DEPTH = data["depth"]
CELL = data["cellSize"]
ORIGIN = data["origin"]

print("3D Grid Shape:", grid.shape)

# ================= LOAD ML MODEL =================
model = joblib.load("Skyroute AI copy/rf_model.pkl")
print("ML Model Loaded")

# ================= WORLD ↔ GRID =================
def world_to_grid(wx, wy, wz):
    gx = int((wx - ORIGIN["x"]) / CELL)
    gy = int(wy / CELL)
    gz = int((wz - ORIGIN["z"]) / CELL)
    return (gx, gy, gz)

def grid_to_world(x, y, z):
    return {
        "x": ORIGIN["x"] + (x + 0.5) * CELL,
        "y": (y + 0.5) * CELL,
        "z": ORIGIN["z"] + (z + 0.5) * CELL
    }

# ================= HEURISTIC =================
def heuristic(a, b):
    return math.sqrt(
        (a[0]-b[0])**2 +
        (a[1]-b[1])**2 +
        (a[2]-b[2])**2
    )

# ================= 26 DIRECTION MOVEMENT =================
def get_neighbors(node):
    x, y, z = node
    neighbors = []

    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            for dz in [-1, 0, 1]:

                if dx == 0 and dy == 0 and dz == 0:
                    continue

                nx, ny, nz = x + dx, y + dy, z + dz
                cost = math.sqrt(dx*dx + dy*dy + dz*dz)

                neighbors.append(((nx, ny, nz), cost))

    return neighbors

# ================= FIND NEAREST FREE =================
def find_nearest_free(point):
    q = deque([point])
    visited = set()

    while q:
        x, y, z = q.popleft()

        if (x, y, z) in visited:
            continue
        visited.add((x, y, z))

        if 0 <= x < WIDTH and 0 <= y < HEIGHT and 0 <= z < DEPTH:

            if grid[x][y][z] == 0:
                return (x, y, z)

            for (nx, ny, nz), _ in get_neighbors((x, y, z)):
                q.append((nx, ny, nz))

    return None

# ================= SMOOTH PATH =================
def smooth_path(path):
    if len(path) < 3:
        return path

    smooth = [path[0]]
    prev_dir = None

    for i in range(1, len(path)):
        prev = path[i-1]
        curr = path[i]

        curr_dir = (
            curr[0]-prev[0],
            curr[1]-prev[1],
            curr[2]-prev[2]
        )

        if prev_dir is not None and curr_dir != prev_dir:
            smooth.append(prev)

        prev_dir = curr_dir

    smooth.append(path[-1])
    return smooth

# ================= A* 3D =================
TURN_PENALTY = 0.4

def astar_3d(start, goal):

    open_list = []
    heapq.heappush(open_list, (0, start))

    g_cost = {start: 0}
    came_from = {}
    explored = set()

    while open_list:

        _, current = heapq.heappop(open_list)

        if current in explored:
            continue

        explored.add(current)

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return smooth_path(path), explored

        for (nx, ny, nz), move_cost in get_neighbors(current):

            if not (0 <= nx < WIDTH and 0 <= ny < HEIGHT and 0 <= nz < DEPTH):
                continue

            if grid[nx][ny][nz] == 1:
                continue

            new_cost = g_cost[current] + move_cost

            if current in came_from:
                prev = came_from[current]

                old_dir = (
                    current[0]-prev[0],
                    current[1]-prev[1],
                    current[2]-prev[2]
                )

                new_dir = (
                    nx-current[0],
                    ny-current[1],
                    nz-current[2]
                )

                if old_dir != new_dir:
                    new_cost += TURN_PENALTY

            neighbor = (nx, ny, nz)

            if neighbor not in g_cost or new_cost < g_cost[neighbor]:
                g_cost[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)

                heapq.heappush(open_list, (priority, neighbor))
                came_from[neighbor] = current

    return None, explored

# ================= VISUALIZATION =================
def visualize_3d(path, explored, start, goal, deliveries):

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')

    ex = [p[0] for p in explored]
    ey = [p[1] for p in explored]
    ez = [p[2] for p in explored]
    ax.scatter(ex, ey, ez, s=4, alpha=0.05, label="Explored Nodes")

    xs = [p[0] for p in path]
    ys = [p[1] for p in path]
    zs = [p[2] for p in path]
    ax.plot(xs, ys, zs, linewidth=3, label="Optimal Path")

    ax.scatter(start[0], start[1], start[2], color='green', s=100, label="Start")
    ax.scatter(goal[0], goal[1], goal[2], color='orange', s=100, label="Goal")

    for i, d in enumerate(deliveries):
        ax.scatter(d[0], d[1], d[2], color='red', s=90,
                   label="Delivery" if i == 0 else "")

    ax.set_title("3D Drone Navigation with Multi Delivery")
    ax.legend()
    plt.show()

# ================= SAVE OUTPUT =================
def save_final_output(path, predicted_time):

    world_path = [grid_to_world(p[0], p[1], p[2]) for p in path]

    output = {
        "path": world_path,
        "predicted_time": float(predicted_time)
    }

    with open("Skyroute AI copy/final_output.json", "w") as f:
        json.dump(output, f, indent=4)

    print("✅ final_output.json saved")

# ================= MULTIPLE SIMULATIONS =================
# ================= MULTIPLE SIMULATIONS =================
# ================= MULTIPLE SIMULATIONS =================
simulations = [
    {
        "start": (24, 3, 24),
        "deliveries": [
            (16, 3, 17),
            (9, 2, 8),
            (7, 2, 6)   # added third delivery
        ],
        "goal": (2, 1, 2)
    },
    {
        "start": (54.82, 5.5, -119.52),
        "deliveries": [
            (75, 5.5, -105),
            (100, 5.5, -85),
            (120, 5.5, -70)   # added third delivery
        ],
        "goal": (135.37, 5.5, -63.04)
    }
]

# ================= RUN =================
for sim_no, sim in enumerate(simulations, start=1):

    print(f"\n========== Simulation {sim_no} ==========")

    start = find_nearest_free(world_to_grid(*sim["start"]))
    deliveries = [find_nearest_free(world_to_grid(*d)) for d in sim["deliveries"]]
    goal = find_nearest_free(world_to_grid(*sim["goal"]))

    print("Start:", start)
    print("Deliveries:", deliveries)
    print("Goal:", goal)

    if start is None or goal is None or None in deliveries:
        print("❌ Invalid points")
        continue

    route = [start] + deliveries + [goal]

    final_path = []
    all_explored = set()

    success = True

    for i in range(len(route)-1):

        segment, explored = astar_3d(route[i], route[i+1])

        if segment is None:
            print("❌ No path in segment", i+1)
            success = False
            break

        if i > 0:
            segment = segment[1:]

        final_path.extend(segment)
        all_explored.update(explored)

    if success:

        path = final_path
        path_length = len(path)
        obstacle_count = np.sum(grid == 1)

        features = [[
            start[0], start[2],
            goal[0], goal[2],
            obstacle_count,
            5,
            np.random.uniform(0, 10),
            100,
            path_length,
            path_length * 0.2,
            np.random.uniform(0, 1)
        ]]

        predicted_time = model.predict(features)[0]

        print("Completed")
        print("Path Length:", path_length)
        print("Predicted Time:", predicted_time)

        visualize_3d(path, all_explored, start, goal, deliveries)
        save_final_output(path, predicted_time)

        input("Press Enter for next simulation...")

print("\n ALL SIMULATIONS FINISHED")