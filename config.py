"""
Global Configuration and Constants for SwarmXplorer.
Defines grid layout, simulation parameters, robot behaviors, and environment states.
"""

import os
import yaml

# Grid cell states
FREE_SPACE = 0
OBSTACLE = 1
UNEXPLORED = -1
VISITED = 2

# Grid dimensions
GRID_WIDTH = 100
GRID_HEIGHT = 100
RESOLUTION = 0.5  # meters per cell

# Simulation settings
SIM_STEPS = 1000
TIME_STEP = 0.1  # seconds per step

# Robot constraints
MAX_SPEED = 2.0  # m/s
MAX_ACCEL = 1.0  # m/s^2
SENSOR_RANGE = 5.0  # meters
BATTERY_DRAIN_RATE = 0.05  # % per step
BATTERY_CHARGE_RATE = 0.5  # % per step


def load_config_from_yaml(filepath="config.yaml"):
    """
    Loads and overrides configuration parameters from a YAML file if present.
    """
    if os.path.exists(filepath):
        try:
            with open(filepath, "r") as f:
                config_data = yaml.safe_load(f)
                if config_data:
                    return config_data
        except Exception as e:
            print(f"Warning: Could not load YAML config: {e}")
    return {}
