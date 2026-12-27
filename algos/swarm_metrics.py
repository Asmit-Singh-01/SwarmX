import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for autonomous multi-agent swarm operations,
    including exploration coverage, dispersion, collision proximity, and task efficiency.
    """

    @staticmethod
    def compute_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the percentage of known free space explored versus total known space.
        """
        if global_map is None or global_map.size == 0:
            return 0.0

        total_cells = np.sum(global_map != unexplored_val)
        if total_cells == 0:
            return 0.0

        # Assuming free space or visited space can be measured
        # Let's count explored non-unexplored cells
        explored_cells = np.sum((global_map != unexplored_val) & (global_map != -2))
        return float(explored_cells) / float(total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance between agents and the swarm centroid
        to measure spatial distribution and formation spread.
        """
        if not agents or len(agents) < 2:
            return 0.0

        positions = np.array([agent.position for agent in agents], dtype=float)
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_minimum_inter_agent_distance(agents):
        """
        Returns the minimum distance between any pair of distinct agents in the swarm,
        useful for safety and collision risk auditing.
        """
        if not agents or len(agents) < 2:
            return float('inf')

        positions = np.array([agent.position for agent in agents], dtype=float)
        min_dist = float('inf')
        n = len(positions)

        for i in range(n):
            for j in range(i + 1, n):
                dist = np.linalg.norm(positions[i] - positions[j])
                if dist < min_dist:
                    min_dist = dist

        return float(min_dist)

    @staticmethod
    def evaluate_swarm_state(agents, global_map):
        """
        Aggregates major swarm telemetry metrics into a single dictionary.
        """
        return {
            "coverage_ratio": SwarmMetrics.compute_coverage(global_map),
            "dispersion": SwarmMetrics.compute_dispersion(agents),
            "min_inter_agent_distance": SwarmMetrics.compute_minimum_inter_agent_distance(agents),
            "active_agent_count": len(agents) if agents else 0
        }
