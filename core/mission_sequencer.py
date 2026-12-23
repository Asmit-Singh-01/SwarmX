import logging

class MissionSequencer:
    """
    Orchestrates high-level swarm mission states and lifecycle transitions
    (e.g., Initialization, Exploration, Replenishment/Rendezvous, Debrief).
    """
    def __init__(self, swarm_controller):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.swarm_controller = swarm_controller
        self.current_state = "INIT"

    def transition_to(self, new_state):
        """
        Transitions the swarm mission state machine to a new phase safely.
        """
        if self.current_state != new_state:
            self.logger.info(f"Mission state transition: {self.current_state} -> {new_state}")
            self.current_state = new_state

    def evaluate_mission_progress(self, metrics):
        """
        Evaluates real-time swarm metrics to dictate automated state switches.
        """
        if self.current_state == "EXPLORATION" and metrics.get("exploration_ratio", 0.0) >= 0.98:
            self.transition_to("RETURN_TO_BASE")
        elif self.current_state == "INIT" and metrics.get("system_ready", False):
            self.transition_to("EXPLORATION")
