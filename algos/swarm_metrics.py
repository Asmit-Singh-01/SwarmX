import numpy as np

class SwarmMetrics:
    """
    Evaluates key performance indicators (KPIs) for multi-agent swarm systems,
    including exploration coverage, swarm dispersion, path efficiency, and fault resilience.
    """

    @staticmethod
    def compute_exploration_coverage(global_map, free_space_val=0, unexplored_val=-1):
        """
        Computes the ratio of explored free/obstacle space over total known space.
        """
        total_cells = global_map.size
        if total_cells == 0:
            return 0.0
        
        explored_cells = np.sum(global_map != unexplored_val)
        return float(explored_cells) / float(total_cells)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average distance of agents from their swarm centroid,
        quantifying swarm spread and spatial coverage.
        """
        if not agents:
            return 0.0

        positions = np.array([agent.position for agent in agents], dtype=float)
        centroid = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - centroid, axis=1)
        return float(np.mean(distances))

    @staticmethod
    def compute_collision_risk(agents, safety_radius=1.0):
        """
        Counts the number of agent pairs currently violating the minimum safety separation radius.
        """
        if len(agents) < 2:
            return 0

        positions = np.array([agent.position for agent in agents], dtype=float)
        n = len(positions)
        violations = 0

        for i in range(n):
            for j in range(i + 1, n):
                dist = np.linalg.norm(positions[i] - positions[j])
                if dist < safety_radius:
                    violations += 1

        return violations

    @staticmethod
    def compute_mission_efficiency(path_lengths, optimal_lengths):
        """
        Computes path stretch ratio: actual path lengths divided by optimal theoretical paths.
        """
        if not path_lengths or not optimal_lengths or len(path_lengths) != len(optimal_lengths):
            return 1.0

        ratios = []
        for actual, optimal in zip(path_lengths, optimal_lengths):
            if optimal > 0:
                ratios.append(actual / optimal)
            else:
                ratios.append(1.0)

        return float(np.mean(ratios))
