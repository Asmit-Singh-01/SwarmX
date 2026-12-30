import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for swarm intelligence exploration and coordination,
    including coverage percentage, dispersion, and task execution efficiency.
    """
    @staticmethod
    def compute_coverage(global_map, free_space_val=0, explored_val=1):
        """
        Computes the percentage of explored free space versus total known free space.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
            
        total_free = np.sum(global_map == free_space_val)
        if total_free == 0:
            return 100.0
            
        explored = np.sum(global_map == explored_val)
        return float(explored / total_free) * 100.0

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance of agents from the swarm centroid (spread/dispersion).
        """
        if not agents or len(agents) <= 1:
            return 0.0
            
        positions = np.array([agent.position for agent in agents])
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))
