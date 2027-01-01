import numpy as np
from config import MAX_SPEED, SENSOR_RANGE
from core.behavior_states import BehaviorState

class RobotAgent:
    """
    Represents an individual autonomous robot agent within the SwarmXplorer framework.
    Manages physical state, kinematics, battery status, and high-level behavioral states.
    """
    def __init__(self, agent_id, initial_position, battery_capacity=100.0):
        self.agent_id = agent_id
        self.position = np.array(initial_position, dtype=float)
        self.velocity = np.zeros(2, dtype=float)
        self.battery = battery_capacity
        self.state = BehaviorState.EXPLORING
        self.current_goal = None
        self.path = []

    def update_position(self, velocity, dt=1.0):
        """
        Updates agent position based on velocity vectors and time step,
        clamping speed to MAX_SPEED.
        """
        speed = np.linalg.norm(velocity)
        if speed > MAX_SPEED:
            velocity = (velocity / speed) * MAX_SPEED
        
        self.velocity = velocity
        self.position += self.velocity * dt

    def set_state(self, new_state):
        """
        Transitions the agent's behavior state.
        """
        self.state = new_state

    def get_info(self):
        """
        Returns summary dictionary of agent state for telemetry and analytics.
        """
        return {
            "agent_id": self.agent_id,
            "position": self.position.tolist(),
            "velocity": self.velocity.tolist(),
            "battery": self.battery,
            "state": self.state.name if hasattr(self.state, "name") else str(self.state),
            "current_goal": self.current_goal
        }
