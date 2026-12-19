import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for multi-agent swarm exploration and coordination.
    Includes coverage ratio, dispersion, path efficiency, and mission execution time.
    """
    @staticmethod
    def compute_coverage(global_map, free_space_val=0, explored_vals=[1, 2]):
        """
        Computes the percentage of environment explored/covered by the swarm.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
        
        total_free = np.sum(global_map == free_space_val) + sum(np.sum(global_map == val) for val in explored_vals)
        if total_free == 0:
            return 0.0
            
        explored_count = sum(np.sum(global_map == val) for val in explored_vals)
        return float(explored_count) / float(total_free)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance between agents and the swarm centroid
        to measure spatial distribution and formation spread.
        """
        if not agents:
            return 0.0
            
        positions = np.array([agent.position for agent in agents])
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_mission_efficiency(path_lengths, optimal_lengths):
        """
        Evaluates path efficiency ratio (optimal_length / actual_length).
        """
        if not path_lengths or not optimal_lengths or len(path_lengths) != len(optimal_lengths):
            return 0.0
            
        ratios = []
        for actual, optimal in zip(path_lengths, optimal_lengths):
            if actual > 0:
                ratios.append(min(1.0, float(optimal) / float(actual)))
        return float(np.mean(ratios)) if ratios else 0.0
