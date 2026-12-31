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
        self.position = np.array(new_position, dtype=float)

    def set_velocity(self, velocity):
        self.velocity = np.array(velocity, dtype=float)

    def consume_battery(self, amount):
        self.battery = max(0.0, self.battery - amount)

    def is_active(self):
        failed_state = getattr(BehaviorState, "FAILED", None)
        fault_state = getattr(BehaviorState, "FAULT_RECOVERY", None)
        blocked = {s for s in (failed_state, fault_state) if s is not None}
        return self.battery > 0.0 and self.state not in blocked

    def to_dict(self):
        return {
            "agent_id": self.agent_id,
            "position": self.position.tolist(),
            "velocity": self.velocity.tolist(),
            "battery": self.battery,
            "state": self.state.name if hasattr(self.state, "name") else str(self.state),
            "capabilities": self.capabilities,
        }
