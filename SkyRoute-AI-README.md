# SkyRoute AI 🚁

AI-based autonomous drone navigation system for constraint-aware route planning and travel-time prediction, in both 2D and 3D environments.

## Features
- 2D and 3D occupancy grid environment generation with static and dynamically placed obstacles
- 2D A* pathfinding with wind-adjusted movement cost
- 3D A* pathfinding with 26-directional movement and Euclidean heuristic
- Navigation graph construction with corner-cutting-safe diagonal movement
- Synthetic dataset generation capturing obstacle count, wind, battery capacity, path length, battery used, and travel time
- Random Forest model (trained on the generated dataset) to predict drone travel time from route and environment features
- 3D visualization of explored nodes and the optimal path using Matplotlib
- Path and prediction output exported to JSON/CSV for downstream use

## Tech Stack
Python, NumPy, Matplotlib, Scikit-learn, Joblib, Pandas

## Project Structure
- `Grid2D.py` / `Grid_Env.py` — 2D occupancy grid creation, obstacle placement, and flyable-address detection
- `3D_test_grid_env.py` — 3D voxel grid environment setup
- `Movement.py` — Navigation graph builder (8-connected movement with diagonal constraints)
- `A_star_navigation.py` — 2D A* pathfinding
- `astar_3D_test.py` — 3D A* pathfinding with 26-direction movement, ML travel-time prediction, and visualization
- `dataset_generator.py` — Generates simulation data (obstacles, wind, battery, path length, travel time) for model training
- `rf_model.pkl` — Trained Random Forest model for travel-time prediction
- `main.py` — Builds the 2D environment and navigation graph

## How It Works
The system models the drone's environment as a 2D or 3D occupancy grid with static obstacles and no-fly zones. A* search generates the shortest valid path between a start and goal position, with movement cost adjusted for wind conditions. A separate dataset generator runs randomized simulations across obstacle layouts, wind, and battery conditions to produce training data, which is used to train a Random Forest model that predicts drone travel time for a given route. The 3D module additionally visualizes explored nodes and the final path, and exports results to JSON for downstream use.

## Run

```bash
pip install numpy matplotlib scikit-learn joblib pandas
python main.py
```

For 3D pathfinding with travel-time prediction:
```bash
python astar_3D_test.py
```
