import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for swarm exploration and coordination,
    including coverage percentage, dispersion, and task completion rates.
    """
    @staticmethod
    def compute_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored space to total reachable free space.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
        
        total_cells = np.sum(global_map != unexplored_val)
        if total_cells == 0:
            return 0.0
            
        explored_cells = np.sum(global_map == free_space_val)
        return float(explored_cells / total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average Euclidean distance between agents to measure swarm spread.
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
