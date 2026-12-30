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
            diff = pos_a - pos_b
            dist = np.linalg.norm(diff)
            
            if dist < 1e-5:
                continue
                
            if dist < separation_dist:
                # Separation: move away from crowded neighbors
                separation_force += (diff / (dist ** 2))
                
            # Cohesion: aggregate towards local neighborhood center
            cohesion_force += pos_b
            neighbor_count += 1

        if neighbor_count > 0:
            cohesion_force /= neighbor_count
            cohesion_force = cohesion_force - pos_a
            if np.linalg.norm(cohesion_force) > 0:
                cohesion_force = cohesion_force / np.linalg.norm(cohesion_force)

        if np.linalg.norm(separation_force) > 0:
            separation_force = separation_force / np.linalg.norm(separation_force)

        return separation_force, cohesion_force
