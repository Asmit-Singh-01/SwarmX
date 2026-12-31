import logging


class MissionSequencer:
    def __init__(self, swarm_manager=None, agent_id=None):
        self.logger = logging.getLogger(self.__class__.__name__)
        self.swarm_manager = swarm_manager
        self.agent_id = agent_id
        self.current_state = "INIT" if agent_id is not None else "IDLE"

    def transition_to(self, new_state):
        if self.current_state != new_state:
            self.logger.info(f"Mission state transition: {self.current_state} -> {new_state}")
            self.current_state = new_state

    def update_state(self, battery_pct=100.0, coverage_pct=0.0, target_reached=False):
        if battery_pct <= 20.0:
            self.current_state = "RETURNING_TO_BASE"
        elif not target_reached:
            self.current_state = "DEPLOYING"
        elif coverage_pct >= 100.0:
            self.current_state = "COMPLETE"
        return self.current_state

    def step(self):
        if self.current_state in ("IDLE", "INIT", "EXPLORING", "DEPLOYING", "RETURNING", "RETURNING_TO_BASE"):
            pass
        else:
            self.logger.warning(f"Unknown mission state encountered: {self.current_state}")
