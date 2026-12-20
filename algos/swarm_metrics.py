import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for autonomous multi-agent swarm systems,
    including exploration coverage, swarm cohesion, and mission efficiency.
    """
    
    @staticmethod
    def calculate_exploration_coverage(global_map, free_space_val=0, explored_val=255):
        """
        Calculates the percentage of the environment explored by the swarm.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
            
        total_cells = global_map.size
        # Count cells that are not marked as completely unexplored/unknown
        explored_cells = np.sum(global_map != free_space_val) # Adjust based on config conventions
        
        # Alternative: Ratio of known cells vs total cells
        known_cells = np.sum((global_map == 0) | (global_map == 255)) # Example placeholders
        return float(np.count_nonzero(global_map)) / float(total_cells) * 100.0

    @staticmethod
    def calculate_swarm_cohesion(agents):
        """
        Computes the average distance of agents from the swarm centroid (dispersion metric).
        """
        if not agents or len(agents) <= 1:
            return 0.0
            
        positions = np.array([agent.position for agent in agents], dtype=float)
        centroid = np.mean(positions, axis=0)
        
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def calculate_mission_efficiency(initial_frontiers_count, remaining_frontiers_count, time_elapsed):
        """
        Measures task completion rate relative to time elapsed.
        """
        if time_elapsed <= 0:
            return 0.0
            
        cleared_frontiers = max(0, initial_frontiers_count - remaining_frontiers_count)
        return float(cleared_frontiers) / float(time_elapsed)
