import numpy as np

class VelocityObstaclePlanner:
    """
    Computes Velocity Obstacles (VO) and Reciprocal Velocity Obstacles (RVO)
    for collision avoidance among dynamic swarm agents in real-time.
    """
    @staticmethod
    def compute_avoidance_velocity(agent, neighbors, goal_velocity, max_speed=2.0, time_horizon=2.0):
        """
        Calculates a safe collision-free velocity vector for an agent given current
        positions and velocities of neighboring agents.
        """
        pref_velocity = np.array(goal_velocity, dtype=float)
        speed = np.linalg.norm(pref_velocity)
        if speed > max_speed:
            pref_velocity = (pref_velocity / speed) * max_speed

        selected_velocity = pref_velocity
        min_pen = float('inf')

        # Sample candidate velocities around the preferred velocity
        angles = np.linspace(0, 2 * np.pi, 16, endpoint=False)
        speeds = np.linspace(0.25 * max_speed, max_speed, 4)
        
        candidates = [np.zeros(2, dtype=float)]
        for s in speeds:
            for a in angles:
                candidates.append(np.array([s * np.cos(a), s * np.sin(a)], dtype=float))
        candidates.append(pref_velocity)

        for cand_v in candidates:
            collision_free = True
            for neighbor in neighbors:
                if neighbor.agent_id == agent.agent_id:
                    continue
                
                rel_pos = neighbor.position - agent.position
                rel_vel = cand_v - neighbor.velocity
                combined_radius = agent.radius + neighbor.radius
                
                dist = np.linalg.norm(rel_pos)
                if dist < combined_radius:
                    collision_free = False
                    break
                
                # Time to collision check within time_horizon
                v_rel_norm = np.linalg.norm(rel_vel)
                if v_rel_norm > 1e-5:
                    proj = np.dot(rel_pos, rel_vel) / v_rel_norm
                    closest_dist = np.sqrt(max(0.0, np.dot(rel_pos, rel_pos) - proj**2))
                    if closest_dist < combined_radius and proj > 0:
                        ttc = (dist - combined_radius) / v_rel_norm
                        if ttc < time_horizon:
                            collision_free = False
                            break

            if collision_free:
                pen = np.linalg.norm(cand_v - pref_velocity)
                if pen < min_pen:
                    min_pen = pen
                    selected_velocity = cand_v

        return selected_velocity
