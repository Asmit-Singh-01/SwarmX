import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for the swarm exploration mission,
    including coverage percentage, path efficiency, collision counts, and mission completion time.
    """
    @staticmethod
    def compute_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored free space versus total known/unexplored space.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
        
        total_cells = np.sum(global_map != unexplored_val)
        if total_cells == 0:
            return 0.0
            
        explored_free = np.sum(global_map == free_space_val)
        return float(explored_free / total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance between agents and the swarm centroid,
        representing spatial distribution and dispersion.
        """
        if not agents:
            return 0.0
            
        positions = np.array([agent.position for agent in agents])
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_path_efficiency(actual_path_length, optimal_straight_line_distance):
        """
        Computes path stretch / efficiency ratio.
        """
        if optimal_straight_line_distance <= 0:
            return 1.0
        return float(optimal_straight_line_distance / max(1e-5, actual_path_length))
