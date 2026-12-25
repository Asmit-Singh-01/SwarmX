import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for multi-agent swarm systems,
    including exploration coverage, swarm dispersion, and path efficiency.
    """
    
    @staticmethod
    def compute_exploration_coverage(occupancy_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored free space to total known space.
        """
        if occupancy_map is None or occupancy_map.size == 0:
            return 0.0
            
        total_cells = np.sum(occupancy_map != unexplored_val)
        if total_cells == 0:
            return 0.0
            
        free_cells = np.sum(occupancy_map == free_space_val)
        return float(free_cells / total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average pairwise distance or spatial variance of the swarm.
        """
        if not agents or len(agents) < 2:
            return 0.0
            
        positions = np.array([agent.position for agent in agents])
        centroid = np.mean(positions, axis=0)
        
        # Compute mean Euclidean distance from the swarm centroid
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_mission_efficiency(path_lengths, optimal_lengths):
        """
        Computes path efficiency ratio (optimal length / actual length).
        """
        if not path_lengths or not optimal_lengths or len(path_lengths) != len(optimal_lengths):
            return 1.0
            
        ratios = []
        for actual, optimal in zip(path_lengths, optimal_lengths):
            if actual > 0:
                ratios.append(min(1.0, float(optimal / actual)))
            else:
                ratios.append(1.0)
                
        return float(np.mean(ratios))
