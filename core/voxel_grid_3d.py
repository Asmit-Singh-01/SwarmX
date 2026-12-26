import numpy as np
from config import OBSTACLE, FREE_SPACE, UNEXPLORED

class VoxelGrid3D:
    """
    3D Voxel Grid representation for volumetric mapping, spatial indexing,
    and 3D obstacle avoidance in aerial/ground swarm operations.
    """
    def __init__(self, bounds_min, bounds_max, resolution=0.5):
        self.bounds_min = np.array(bounds_min, dtype=float)
        self.bounds_max = np.array(bounds_max, dtype=float)
        self.resolution = float(resolution)
        
        self.dims = np.ceil((self.bounds_max - self.bounds_min) / self.resolution).astype(int)
        self.grid = np.full(self.dims, UNEXPLORED, dtype=np.int8)

    def world_to_voxel(self, pos):
        """Convert 3D world coordinates to voxel grid indices."""
        idx = np.floor((pos - self.bounds_min) / self.resolution).astype(int)
        return tuple(idx)

    def voxel_to_world(self, idx):
        """Convert voxel grid indices to world coordinates (voxel center)."""
        return self.bounds_min + (np.array(idx, dtype=float) + 0.5) * self.resolution

    def is_in_bounds(self, idx):
        """Check if voxel indices are within grid bounds."""
        return all(0 <= idx[i] < self.dims[i] for i in range(3))

    def set_voxel(self, pos, state):
        """Set the state of a voxel corresponding to a world position."""
        idx = self.world_to_voxel(pos)
        if self.is_in_bounds(idx):
            self.grid[idx] = state
            return True
        return False

    def get_voxel(self, pos):
        """Get the state of a voxel at a world position."""
        idx = self.world_to_voxel(pos)
        if self.is_in_bounds(idx):
            return self.grid[idx]
        return None
