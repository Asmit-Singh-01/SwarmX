import numpy as np
from core.behavior_states import BehaviorState

class RobotAgent:
    """
    Represents an individual autonomous robot agent within the SwarmXplorer framework.
    Manages position, velocity, battery state, communication range, sensor models,
    and behavioral execution states.
    """
    def __init__(self, agent_id, position, capabilities=None, max_battery=100.0):
        self.agent_id = agent_id
        self.position = np.array(position, dtype=float)
        self.velocity = np.zeros(2, dtype=float)
        self.capabilities = capabilities or ["exploration", "mapping"]
        self.battery = max_battery
        self.max_battery = max_battery
        self.state = BehaviorState.EXPLORING
        self.current_goal = None
        self.path = []

    def update_position(self, new_position):
        """
        Updates the physical 2D coordinates of the agent.
        """
        self.position = np.array(new_position, dtype=float)

    def set_velocity(self, velocity):
        """
        Sets the current linear velocity vector of the agent.
        """
        self.velocity = np.array(velocity, dtype=float)

    def consume_battery(self, amount):
        """
        Decreases the agent's battery level by a specified consumption amount,
        flooring at 0.0.
        """
        self.battery = max(0.0, self.battery - amount)

    def is_active(self):
        """
        Determines whether the agent has operational battery and is not in fault recovery.
        """
        failed_state = getattr(BehaviorState, "FAILED", None)
        fault_state = getattr(BehaviorState, "FAULT_RECOVERY", None)
        blocked = {s for s in (failed_state, fault_state) if s is not None}
        return self.battery > 0.0 and self.state not in blocked

    def to_dict(self):
        """
        Serializes agent state into a dictionary for telemetry and monitoring.
        """
        return {
            "agent_id": self.agent_id,
            "position": self.position.tolist(),
            "velocity": self.velocity.tolist(),
            "battery": self.battery,
            "state": self.state.name if hasattr(self.state, "name") else str(self.state),
            "capabilities": self.capabilities
        }
