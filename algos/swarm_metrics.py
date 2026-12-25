import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for autonomous multi-agent swarm systems,
    including exploration coverage ratio, swarm cohesion, dispersion, and task completion efficiency.
    """

    @staticmethod
    def compute_exploration_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored free space versus total known/unexplored space.
        """
        if global_map is None or global_map.size == 0:
            return 0.0
        
        total_cells = global_map.size
        unexplored_cells = np.sum(global_map == unexplored_val)
        explored_cells = total_cells - unexplored_cells

        if total_cells == 0:
            return 0.0

        return float(explored_cells / total_cells)

    @staticmethod
    def compute_swarm_cohesion(agents):
        """
        Computes the average distance of each agent to the swarm's centroid.
        """
        if not agents or len(agents) <= 1:
            return 0.0

        positions = np.array([agent.position for agent in agents], dtype=float)
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        
        return float(np.mean(distances))

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the maximum inter-agent distance (swarm diameter).
        """
        if not agents or len(agents) <= 1:
            return 0.0

        positions = np.array([agent.position for agent in agents], dtype=float)
        max_dist = 0.0
        n = len(positions)

        for i in range(n):
            for j in range(i + 1, n):
                dist = np.linalg.norm(positions[i] - positions[j])
                if dist > max_dist:
                    max_dist = dist

        return float(max_dist)
