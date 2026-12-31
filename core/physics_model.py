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


class DifferentialDrivePhysics(PhysicsModel):
    """Compatibility wrapper for tests expecting DifferentialDrivePhysics."""
    def __init__(self, wheel_base=0.5, max_speed=5.0):
        self.wheel_base = wheel_base
        self.max_speed = max_speed

    def step(self, state, linear_vel, angular_vel, dt=0.1):
        x, y, theta = state
        v = float(np.clip(linear_vel, -self.max_speed, self.max_speed))
        new_theta = theta + angular_vel * dt
        new_x = x + v * np.cos(new_theta) * dt
        new_y = y + v * np.sin(new_theta) * dt
        return np.array([new_x, new_y, new_theta], dtype=float)
