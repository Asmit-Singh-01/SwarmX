import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for multi-agent swarm exploration and navigation.
    """
    @staticmethod
    def calculate_exploration_ratio(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored space relative to total known space.
        """
        total_cells = global_map.size
        if total_cells == 0:
            return 0.0
            
        unexplored_count = np.sum(global_map == unexplored_val)
        explored_count = total_cells - unexplored_count
        return float(explored_count) / float(total_cells)

    @staticmethod
    def calculate_dispersion(agents):
        """
        Computes the average pairwise distance or spatial variance of the swarm.
        """
        if not agents or len(agents) < 2:
            return 0.0
            
        positions = np.array([agent.position for agent in agents])
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def calculate_path_efficiency(actual_path_length, optimal_straight_line):
        """
        Computes path efficiency ratio (optimal / actual).
        """
        if actual_path_length <= 0:
            return 1.0
        return float(optimal_straight_line) / float(actual_path_length)
