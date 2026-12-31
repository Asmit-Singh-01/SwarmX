import numpy as np
from config import OBSTACLE, FREE_SPACE, UNEXPLORED


class VoxelGrid3D:
    def __init__(
        self,
        bounds_min=None,
        bounds_max=None,
        resolution=0.5,
        width=None,
        height=None,
        depth=None,
    ):
        if width is not None and height is not None and depth is not None:
            self.bounds_min = np.array([0.0, 0.0, 0.0], dtype=float)
            self.bounds_max = np.array([float(width), float(height), float(depth)], dtype=float)
            self.resolution = 1.0
            self.dims = np.array([int(width), int(height), int(depth)], dtype=int)
        else:
            self.bounds_min = np.array(bounds_min, dtype=float)
            self.bounds_max = np.array(bounds_max, dtype=float)
            self.resolution = float(resolution)
            self.dims = np.ceil((self.bounds_max - self.bounds_min) / self.resolution).astype(int)

        self.grid = np.full(self.dims, UNEXPLORED, dtype=np.int8)

    def world_to_voxel(self, pos):
        idx = np.floor((np.asarray(pos, dtype=float) - self.bounds_min) / self.resolution).astype(int)
        return tuple(idx)

    def voxel_to_world(self, idx):
        return self.bounds_min + (np.array(idx, dtype=float) + 0.5) * self.resolution

    def is_in_bounds(self, idx):
        return all(0 <= idx[i] < self.dims[i] for i in range(3))

    def set_voxel(self, pos, state):
        idx = self.world_to_voxel(pos)
        if self.is_in_bounds(idx):
            self.grid[idx] = state
            return True
        return False

    def get_voxel(self, pos):
        idx = self.world_to_voxel(pos)
        if self.is_in_bounds(idx):
            return self.grid[idx]
        return None

    def update_voxel(self, x, y, z, state):
        if 0 <= x < self.dims[0] and 0 <= y < self.dims[1] and 0 <= z < self.dims[2]:
            self.grid[x, y, z] = state
            return True
        return False

    def get_local_volume(self, center, radius=1):
        cx, cy, cz = [int(v) for v in center]
        x0, x1 = max(0, cx - radius), min(self.dims[0], cx + radius + 1)
        y0, y1 = max(0, cy - radius), min(self.dims[1], cy + radius + 1)
        z0, z1 = max(0, cz - radius), min(self.dims[2], cz + radius + 1)
        return self.grid[x0:x1, y0:y1, z0:z1]
