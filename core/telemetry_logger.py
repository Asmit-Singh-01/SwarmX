import json
import os
from datetime import datetime, timezone


class SwarmTelemetryLogger:
    """
    Records and exports real-time swarm mission telemetry data into a structured
    JSON blackbox log file for post-mission analytics and safety auditing.
    """

    def __init__(self, log_dir="logs", run_id=None):
        self.log_dir = log_dir
        os.makedirs(self.log_dir, exist_ok=True)
        stamp = run_id or datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        self.log_file_path = os.path.join(self.log_dir, f"mission_telemetry_{stamp}.json")
        self.session_logs = []

    def log_step(self, step_num, agents, global_coverage, leader_id):
        """Records telemetry snapshot for a specific simulation step."""
        target_leader = int(leader_id) if leader_id is not None else -1
        serialized_agents = []

        for a in agents or []:
            pos = getattr(a, "position", [0, 0])
            target = getattr(a, "current_target", None)
            serialized_agents.append(
                {
                    "agent_id": int(getattr(a, "agent_id", 0)),
                    "position": [int(p) for p in pos],
                    "capability": str(getattr(a, "capability", "GENERAL")),
                    "distance_traveled": int(getattr(a, "total_distance_traveled", 0)),
                    "current_target": [int(p) for p in target] if target is not None else None,
                }
            )

        step_data = {
            "step": int(step_num),
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "global_coverage_pct": round(float(global_coverage), 2),
            "leader_id": target_leader,
            "agents": serialized_agents,
        }
        self.session_logs.append(step_data)

    def get_summary(self):
        """Returns a compact summary of the recorded mission session."""
        final_coverage = (
            self.session_logs[-1]["global_coverage_pct"] if self.session_logs else 0.0
        )
        return {
            "total_steps_logged": len(self.session_logs),
            "final_global_coverage_pct": final_coverage,
            "log_file": self.log_file_path,
        }

    def save_to_disk(self, write_latest_alias=False):
        """Flushes session telemetry logs to permanent JSON storage."""
        os.makedirs(self.log_dir, exist_ok=True)
        with open(self.log_file_path, "w", encoding="utf-8") as f:
            json.dump(self.session_logs, f, indent=4)

        if write_latest_alias:
            latest_path = os.path.join(self.log_dir, "latest_mission_telemetry.json")
            with open(latest_path, "w", encoding="utf-8") as f:
                json.dump(self.session_logs, f, indent=4)

        return self.log_file_path
