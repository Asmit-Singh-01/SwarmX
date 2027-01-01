import numpy as np

class FlockingController:
    @staticmethod
    def compute_flocking_vector(agent, all_agents, separation_dist=2.0):
        """
        Computes Reynolds-based flocking steering vectors (Separation, Cohesion).
        """
        pos_a = agent.position
        separation_force = np.zeros(2, dtype=float)
        cohesion_force = np.zeros(2, dtype=float)
        neighbor_count = 0

        for other in all_agents:
            if other.agent_id == agent.agent_id:
                continue
            pos_b = other.position
            dist = np.linalg.norm(pos_a - pos_b)
            if dist < 1e-5:
                continue
            
            if dist < separation_dist:
                # Separation: steer away from close neighbors
                diff = pos_a - pos_b
                separation_force += diff / (dist ** 2)
            
            # Cohesion: steer towards center of mass of neighbors
            cohesion_force += pos_b
            neighbor_count += 1

        if neighbor_count > 0:
            cohesion_force /= neighbor_count
            cohesion_force = cohesion_force - pos_a
            cohesion_norm = np.linalg.norm(cohesion_force)
            if cohesion_norm > 1e-5:
                cohesion_force = cohesion_force / cohesion_norm

        sep_norm = np.linalg.norm(separation_force)
        if sep_norm > 1e-5:
            separation_force = separation_force / sep_norm

        return separation_force, cohesion_force
