import numpy as np
from algos.frontier_detector import FrontierDetector

class FrontierSearchManager:
    """
    Core manager bridging local sensor occupancy maps, frontier detection,
    and decentralized task allocation pipelines.
    """
    
    @staticmethod
    def scan_and_cluster_frontiers(occupancy_grid):
        """
        Scans the given occupancy grid and returns extracted frontier clusters.
        
        Args:
            occupancy_grid (np.ndarray): 2D array representing the local environment map.
            
        Returns:
            list: List of detected frontier coordinate clusters.
        """
        if occupancy_grid is None or occupancy_grid.size == 0:
            return []
            
        return FrontierDetector.extract_frontiers(occupancy_grid)
