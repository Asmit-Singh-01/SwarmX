import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for swarm robotic exploration and coordination,
    including coverage ratio, dispersion, path efficiency, and mission completion time.
    """
    @staticmethod
    def compute_coverage(global_map, free_space_val=0, explored_val=255):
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
        Computes the average inter-agent distance and spatial spread.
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
    def compute_mission_stats(agents, mission_start_time, current_time):
        """
        Returns summary statistics for the ongoing swarm mission.
        """
        elapsed_time = current_time - mission_start_time
        active_count = sum(1 for a in agents if getattr(a, 'alive', True))
        
        return {
            "elapsed_time": elapsed_time,
            "active_agents": active_count,
            "total_agents": len(agents)
        }
