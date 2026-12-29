import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for swarm exploration and coordination,
    including coverage percentage, path efficiency, and dispersion.
    """
    @staticmethod
    def calculate_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Calculates the percentage of the known environment explored by the swarm.
        """
        total_cells = global_map.size
        if total_cells == 0:
            return 0.0
        
        explored_cells = np.sum(global_map != unexplored_val)
        return float(explored_cells) / float(total_cells) * 100.0

    @staticmethod
    def calculate_dispersion(agents):
        """
        Computes the spatial dispersion (variance of positions) of the swarm.
        """
        if not agents or len(agents) < 2:
            return 0.0
            
        positions = np.array([agent.position for agent in agents])
        mean_pos = np.mean(positions, axis=0)
        variance = np.mean(np.sum((positions - mean_pos) ** 2, axis=1))
        return float(variance)
