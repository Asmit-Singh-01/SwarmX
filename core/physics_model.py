import numpy as np


class PhysicsModel:
    @staticmethod
    def update_position(position, velocity, acceleration, dt=1.0, max_speed=5.0):
        vel = np.array(velocity, dtype=float) + np.array(acceleration, dtype=float) * dt
        speed = np.linalg.norm(vel)
        if speed > max_speed:
            vel = (vel / speed) * max_speed

        pos = np.array(position, dtype=float) + vel * dt
        return pos, vel


class DifferentialDrivePhysics(PhysicsModel):
    def __init__(self, wheel_base=0.5, max_speed=5.0, max_linear_speed=None):
        self.wheel_base = wheel_base
        self.max_speed = max_linear_speed if max_linear_speed is not None else max_speed

    def compute_kinematic_step(self, start, target, dt=1.0):
        s = np.array(start, dtype=float)
        t = np.array(target, dtype=float)
        delta = t - s
        dist = float(np.linalg.norm(delta))
        if dist == 0.0:
            return s
        step_dist = min(dist, self.max_speed * dt)
        return s + (delta / dist) * step_dist

    def step(self, state, linear_vel, angular_vel, dt=0.1):
        x, y, theta = state
        v = float(np.clip(linear_vel, -self.max_speed, self.max_speed))
        new_theta = theta + angular_vel * dt
        new_x = x + v * np.cos(new_theta) * dt
        new_y = y + v * np.sin(new_theta) * dt
        return np.array([new_x, new_y, new_theta], dtype=float)
