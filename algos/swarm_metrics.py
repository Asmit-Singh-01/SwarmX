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
        
        explored_cells = np.sum((global_map != unexplored_val))
        return float(explored_cells) / float(total_cells) * 100.0

    @staticmethod
    def calculate_dispersion(agents):
        """
        Calculates the average distance between agents to measure swarm spread.
        """
        if len(agents) < 2:
            return 0.0

        positions = np.array([agent.position for agent in agents])
        n = len(positions)
        total_dist = 0.0
        count = 0

        for i in range(n):
            for j in range(i + 1, n):
                total_dist += np.linalg.norm(positions[i] - positions[j])
                count += 1

        return float(total_dist / count) if count > 0 else 0.0

    @staticmethod
    def compute_path_efficiency(actual_path_length, optimal_path_length):
        """
        Computes the ratio of optimal to actual path length.
        """
        if actual_path_length <= 0:
            return 1.0
        return float(optimal_path_length) / float(actual_path_length)
