import json
import os
import numpy as np


class PoCSimulationEngine:
    """
    Executes a controlled multi-agent swarm mission and records
    frame-by-frame spatial logs for PoC visualization and auditing.
    """

    def __init__(self, width: int = 20, height: int = 20):
        self.width = max(5, int(width))
        self.height = max(5, int(height))
        self.grid = np.zeros((self.height, self.width), dtype=int)
        self.frames_history = []

    def setup_obstacle_course(self):
        # Reset grid and place safe obstacles bounded within grid dimensions
        self.grid = np.zeros((self.height, self.width), dtype=int)
        h, w = self.grid.shape

        if h > 10 and w > 10:
            self.grid[5 : min(15, h), min(8, w - 1) : min(10, w)] = 1
            self.grid[min(10, h - 1), min(2, w - 1) : min(6, w)] = 1
        else:
            self.grid[min(2, h - 1), min(2, w - 1)] = 1

    def _is_walkable(self, x: int, y: int) -> bool:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False
        return self.grid[y, x] == 0

    def run_simulation_steps(self, steps: int = 15):
        self.setup_obstacle_course()
        self.frames_history = []

        agents = [
            {"id": 0, "pos": [2, 2], "cap": "AIR", "path": [[2, 2]]},
            {"id": 1, "pos": [2, min(18, self.height - 1)], "cap": "LAND", "path": [[2, min(18, self.height - 1)]]},
            {"id": 2, "pos": [min(18, self.width - 1), 2], "cap": "UNDERGROUND", "path": [[min(18, self.width - 1), 2]]},
        ]

        for step in range(max(1, int(steps))):
            frame_data = {"step": step, "agents": []}

            for agent in agents:
                curr_x, curr_y = agent["pos"]
                next_x, next_y = curr_x, curr_y

                if step < 8:
                    next_x += 1
                else:
                    next_y += 1

                next_x = max(0, min(next_x, self.width - 1))
                next_y = max(0, min(next_y, self.height - 1))

                # Only move if target cell is free; otherwise hold position
                if self._is_walkable(next_x, next_y):
                    curr_x, curr_y = next_x, next_y

                agent["pos"] = [curr_x, curr_y]
                agent["path"].append([curr_x, curr_y])

                frame_data["agents"].append(
                    {
                        "id": agent["id"],
                        "capability": agent["cap"],
                        "position": [curr_x, curr_y],
                    }
                )

            self.frames_history.append(frame_data)

        return self.frames_history

    def export_poc_recording(self, filepath: str = "logs/poc_demo_recording.json", steps: int = 15):
        os.makedirs(os.path.dirname(filepath) or ".", exist_ok=True)
        history = self.run_simulation_steps(steps=steps)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(history, f, indent=4)
        print(f"[PoC Engine] Simulation recording exported to {filepath}")
        return filepath


if __name__ == "__main__":
    sim = PoCSimulationEngine()
    sim.export_poc_recording()
