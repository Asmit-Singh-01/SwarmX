import numpy as np

class SwarmMetrics:
    """
    Computes performance metrics for swarm intelligence and multi-robot systems,
    including coverage ratio, dispersion, path efficiency, and mission completion time.
    """
    @staticmethod
    def compute_coverage(global_map, free_space_val=0, explored_val=1):
        """
        Calculates the percentage of explored free space relative to total free space.
        """
        free_mask = (global_map == free_space_val) | (global_map == explored_val)
        total_free = np.sum(free_mask)
        if total_free == 0:
            return 0.0
        
        # Explored cells are those not equal to an unexplored sentinel, e.g., -1
        explored = np.sum(global_map != -1) & np.sum(free_mask)
        return float(explored) / float(total_free)

    @staticmethod
    def compute_dispersion(agents):
        """
        Computes the average pairwise distance or spread of the swarm.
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
    def compute_task_efficiency(completed_tasks, total_time):
        """
        Computes task completion throughput per unit time.
        """
        if total_time <= 0:
            return 0.0
        return float(completed_tasks) / float(total_time)
