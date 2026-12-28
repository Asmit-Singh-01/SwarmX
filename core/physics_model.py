import numpy as np

class PhysicsModel:
    """
    Simulates basic kinematic and dynamic movement for swarm agents,
    incorporating velocity, acceleration limits, and friction.
    """
    @staticmethod
    def update_position(position, velocity, acceleration, dt=1.0, max_speed=5.0):
        """
        Updates agent position and velocity given current state and acceleration command.
        """
        vel = np.array(velocity, dtype=float) + np.array(acceleration, dtype=float) * dt
        speed = np.linalg.norm(vel)
        if speed > max_speed:
            vel = (vel / speed) * max_speed
        
        pos = np.array(position, dtype=float) + vel * dt
        return pos, vel
