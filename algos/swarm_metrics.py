import numpy as np

class SwarmMetricsCalculator:
    """
    Computes real-time swarm exploration efficiency, dispersion, and coverage metrics.
    """
    @staticmethod
    def calculate_coverage(global_map, free_val=0, unexplored_val=127):
        total_known = np.sum(global_map != unexplored_val)
        total_cells = global_map.size
        if total_cells == 0:
            return 0.0
        return float(total_known) / float(total_cells)

    @staticmethod
    def calculate_dispersion(agents):
        if not agents or len(agents) < 2:
            return 0.0
        positions = np.array([agent.position for agent in agents])
        mean_pos = np.mean(positions, axis=0)
        distances = np.linalg.norm(positions - mean_pos, axis=1)
        return float(np.mean(distances))
