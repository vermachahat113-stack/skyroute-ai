import os
import csv
import random
import numpy as np
import heapq

from Grid2D_7th import grid as grid7_base   # Make sure file renamed properly

OUTPUT_FILE = "drone_navigation_dataset.csv"
BASE_SPEED = 15


# ======================================================
# A* ALGORITHM
# ======================================================

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def is_blocked(grid, x, y):
    return grid[x][y] in [1, 3, 6]


def a_star(grid, start, goal, wind):

    open_list = []
    heapq.heappush(open_list, (0, start))
    g_cost = {start: 0}

    while open_list:
        _, current = heapq.heappop(open_list)

        if current == goal:
            return g_cost[current]

        x, y = current
        neighbors = [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]

        for nx, ny in neighbors:

            if not (0 <= nx < grid.shape[0] and 0 <= ny < grid.shape[1]):
                continue

            if is_blocked(grid, nx, ny):
                continue

            move_cost = 1 + (wind * 0.05)
            new_cost = g_cost[current] + move_cost

            if (nx, ny) not in g_cost or new_cost < g_cost[(nx, ny)]:
                g_cost[(nx, ny)] = new_cost
                priority = new_cost + heuristic((nx, ny), goal)
                heapq.heappush(open_list, (priority, (nx, ny)))

    return None


# ======================================================
# GRID 7 GENERATOR (Dynamic)
# ======================================================

def generate_grid7():

    new_grid = grid7_base.copy()

    # Dynamic clutter every iteration
    clutter_cells = random.randint(50, 200)

    for _ in range(clutter_cells):
        x = random.randint(0, new_grid.shape[0] - 1)
        y = random.randint(0, new_grid.shape[1] - 1)

        if new_grid[x, y] == 0:
            new_grid[x, y] = 1

    obstacle_count = int((new_grid == 1).sum())

    return new_grid, obstacle_count


# ======================================================
# APPEND FUNCTION
# ======================================================

def append_data_for_grid(grid_id, generate_function, iterations):

    with open(OUTPUT_FILE, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        iteration = 1

        while iteration <= iterations:

            grid, obstacle_count = generate_function()

            wind = random.uniform(0, 8)
            battery = random.uniform(150, 300)

            flyable = [
                (x, y)
                for x in range(grid.shape[0])
                for y in range(grid.shape[1])
                if not is_blocked(grid, x, y)
            ]

            if len(flyable) < 2:
                continue

            start = random.choice(flyable)
            goal = random.choice(flyable)

            if start == goal:
                continue

            path_length = a_star(grid, start, goal, wind)

            if path_length is None:
                continue

            battery_used = path_length * (1 + wind * 0.1)

            if battery_used > battery:
                continue

            effective_speed = BASE_SPEED - (wind * 0.3)

            if effective_speed <= 0:
                continue

            travel_time = path_length / effective_speed

            writer.writerow([
                grid_id,
                iteration,
                start[0], start[1],
                goal[0], goal[1],
                obstacle_count,
                round(wind, 2),
                round(battery, 2),
                round(path_length, 2),
                round(battery_used, 2),
                round(travel_time, 2)
            ])

            print(f"Grid {grid_id} Iteration {iteration} done.")
            iteration += 1


# ======================================================
# MAIN (ONLY GRID 7)
# ======================================================

if __name__ == "__main__":

    if not os.path.exists(OUTPUT_FILE):
        print("Dataset file not found! Make sure previous dataset exists.")
    else:
        append_data_for_grid(7, generate_grid7, 50)
        print("\nGrid 7 data successfully appended!")