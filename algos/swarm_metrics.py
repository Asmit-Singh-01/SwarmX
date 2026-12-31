import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for autonomous swarm exploration,
    including coverage ratio, dispersion, path efficiency, and mission execution time.
    """
    @staticmethod
    def compute_exploration_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored space relative to total known space.
        """
        grid = np.asarray(global_map)
        if grid.size == 0:
            return 0.0
        
        total_cells = grid.size
        unexplored_cells = np.sum(grid == unexplored_val)
        explored_cells = total_cells - unexplored_cells
        
        return float(explored_cells) / float(total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance of agents from their centroid to measure
        spatial distribution and formation spread.
        """
        if not agents:
            return 0.0

        positions = np.array([agent.position for agent in agents], dtype=float)
        if len(positions) <= 1:
            return 0.0

        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_path_efficiency(actual_path_length, optimal_path_length):
        """
        Computes ratio of optimal path length to actual traveled path length.
        """
        if actual_path_length <= 0:
            return 0.0
        return float(optimal_path_length) / float(actual_path_length)
