import numpy as np
from core.behavior_states import BehaviorState


class RobotAgent:
    def __init__(
        self,
        agent_id,
        position=None,
        capabilities=None,
        max_battery=100.0,
        start_x=0.0,
        start_y=0.0,
        capability=None,
        map_shape=(20, 20),
    ):
        self.agent_id = agent_id
        if position is None:
            position = [start_x, start_y]
        self.position = np.array(position, dtype=float)
        self.velocity = np.zeros(2, dtype=float)

        if capability is not None:
            self.capabilities = [capability]
        else:
            self.capabilities = list(capabilities) if capabilities else ["exploration", "mapping"]
        self.capability = capability or self.capabilities[0]

        self.battery = max_battery
        self.max_battery = max_battery
        self.state = BehaviorState.EXPLORING
        self.current_goal = None
        self.path = []
        self.total_distance_traveled = 0.0
        self.local_map = np.zeros(map_shape, dtype=int)

    def update_position(self, new_position):
        new_pos = np.array(new_position, dtype=float)
        self.total_distance_traveled += float(np.linalg.norm(new_pos - self.position))
        self.position = new_pos

    def set_velocity(self, velocity):
        self.velocity = np.array(velocity, dtype=float)

    def consume_battery(self, amount):
        self.battery = max(0.0, self.battery - amount)

    def is_active(self):
        failed_state = getattr(BehaviorState, "FAILED", None)
        fault_state = getattr(BehaviorState, "FAULT_RECOVERY", None)
        blocked = {s for s in (failed_state, fault_state) if s is not None}
        return self.battery > 0.0 and self.state not in blocked

    def step(self, env_grid=None, agents=None, assigned_target=None, step_size=1.0):
        """Advances agent one simulation tick toward assigned_target."""
        if not self.is_active():
            return self.position

        target = assigned_target if assigned_target is not None else self.current_goal
        if target is None:
            return self.position

        target_arr = np.array(target[:2], dtype=float)
        delta = target_arr - self.position
        dist = float(np.linalg.norm(delta))

        if dist > 0.0:
            move_dist = min(dist, float(step_size))
            direction = delta / dist
            candidate = self.position + direction * move_dist

            if env_grid is not None:
                grid = np.asarray(env_grid)
                h, w = grid.shape[:2]
                gx = int(np.clip(round(candidate[0]), 0, w - 1))
                gy = int(np.clip(round(candidate[1]), 0, h - 1))
                if grid[gy, gx] != 0:
                    candidate = self.position.copy()

            self.set_velocity(candidate - self.position)
            self.update_position(candidate)
            self.consume_battery(0.1)

        return self.position

    def to_dict(self):
        return {
            "agent_id": self.agent_id,
            "position": self.position.tolist(),
            "velocity": self.velocity.tolist(),
            "battery": self.battery,
            "state": self.state.name if hasattr(self.state, "name") else str(self.state),
            "capabilities": self.capabilities,
        }
