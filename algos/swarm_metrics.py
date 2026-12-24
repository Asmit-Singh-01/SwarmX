import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for swarm intelligence and exploration efficiency:
    - Coverage ratio (percentage of environment explored)
    - Dispersion / spread
    - Mission completion time / energy usage efficiency
    """
    
    @staticmethod
    def compute_coverage_ratio(global_map, unexplored_val=0):
        """
        Computes the ratio of explored space versus total map space.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
        
        total_cells = global_map.size
        unexplored_cells = np.sum(global_map == unexplored_val)
        explored_cells = total_cells - unexplored_cells
        
        return float(explored_cells) / float(total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance between agents and their centroid (dispersion metric).
        """
        if not agents or len(agents) <= 1:
            return 0.0
        
        positions = np.array([agent.position for agent in agents], dtype=float)
        centroid = np.mean(positions, axis=0)
        
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_swarm_cohesion(agents, threshold=5.0):
        """
        Computes the percentage of agents within communication/cohesion range of the swarm.
        """
        if not agents or len(agents) <= 1:
            return 1.0
        
        positions = np.array([agent.position for agent in agents], dtype=float)
        n = len(agents)
        connected_pairs = 0
        total_pairs = 0

        for i in range(n):
            for j in range(i + 1, n):
                total_pairs += 1
                dist = np.linalg.norm(positions[i] - positions[j])
                if dist <= threshold:
                    connected_pairs += 1

        if total_pairs == 0:
            return 1.0
        return float(connected_pairs) / float(total_pairs)
