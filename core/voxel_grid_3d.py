import numpy as np
from config import OBSTACLE, FREE_SPACE, UNEXPLORED

class VoxelGrid3D:
    """
    3D Voxel Grid mapping for spatial swarm navigation, aerial elevation profiling, 
    and volumetric obstacle avoidance.
    """
    def __init__(self, width=50, height=50, depth=10, resolution=1.0):
        self.width = width
        self.height = height
        self.depth = depth
        self.resolution = resolution
        # Initialize grid with UNEXPLORED state
        self.grid = np.full((depth, height, width), UNEXPLORED, dtype=np.int8)

    def world_to_voxel(self, pos):
        """Converts continuous 3D world coordinates to discrete voxel indices."""
        x = int(np.floor(pos[0] / self.resolution))
        y = int(np.floor(pos[1] / self.resolution))
        z = int(np.floor(pos[2] / self.resolution)) if len(pos) > 2 else 0
        return (x, y, z)

    def voxel_to_world(self, voxel):
        """Converts discrete voxel indices to continuous 3D world coordinates."""
        x = (voxel[0] + 0.5) * self.resolution
        y = (voxel[1] + 0.5) * self.resolution
        z = (voxel[2] + 0.5) * self.resolution if len(voxel) > 2 else 0.0
        return np.array([x, y, z], dtype=float)

    def is_within_bounds(self, voxel):
        x, y, z = voxel
        return (0 <= x < self.width) and (0 <= y < self.height) and (0 <= z < self.depth)

    def set_voxel(self, voxel, state):
        """Sets the occupancy state of a specific voxel."""
        if self.is_within_bounds(voxel):
            self.grid[voxel[2], voxel[1], voxel[0]] = state

    def get_voxel(self, voxel):
        """Retrieves the occupancy state of a specific voxel."""
        if self.is_within_bounds(voxel):
            return self.grid[voxel[2], voxel[1], voxel[0]]
        return None
