import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for autonomous multi-agent swarm systems,
    including exploration coverage, swarm dispersion, and path efficiency.
    """
    
    @staticmethod
    def compute_exploration_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored space vs total traversable/known environment.
        """
        total_cells = global_map.size
        if total_cells == 0:
            return 0.0
            
        unexplored_count = np.sum(global_map == unexplored_val)
        explored_count = total_cells - unexplored_count
        
        return float(explored_count) / float(total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance between agents to measure swarm spread.
        """
        if not agents or len(agents) < 2:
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
        Computes path efficiency ratio (optimal / actual).
        """
        if actual_path_length <= 0:
            return 0.0
        return min(1.0, float(optimal_path_length) / float(actual_path_length))
