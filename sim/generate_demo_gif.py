import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import imageio.v2 as imageio

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config import GRID_WIDTH, GRID_HEIGHT, FREE_SPACE, OBSTACLE, UNEXPLORED
from core.robot_agent import RobotAgent
from algos.market_auction import MarketAuction


def main():
    os.makedirs("assets", exist_ok=True)
    frames_dir = "assets/tmp_frames"
    os.makedirs(frames_dir, exist_ok=True)

    env_grid = np.full((GRID_HEIGHT, GRID_WIDTH), FREE_SPACE, dtype=int)
    env_grid[5:12, 8:10] = OBSTACLE

    agents = [
        RobotAgent(agent_id=0, start_x=2, start_y=2, capability="AIR"),
        RobotAgent(agent_id=1, start_x=2, start_y=18, capability="LAND"),
        RobotAgent(agent_id=2, start_x=18, start_y=2, capability="LAND"),
        RobotAgent(agent_id=3, start_x=18, start_y=18, capability="AIR"),
        RobotAgent(agent_id=4, start_x=10, start_y=2, capability="LAND"),
        RobotAgent(agent_id=5, start_x=10, start_y=18, capability="AIR"),
    ]

    frontiers = [[10, 5], [15, 15], [5, 15], [12, 12], [16, 6], [4, 10]]
    colors = ["#00d4ff", "#ff6b35", "#2ecc71", "#f1c40f", "#9b59b6", "#ff4757"]
    frame_paths = []
    max_steps = 20

    for step in range(max_steps):
        allocations = MarketAuction.run_auction(agents, frontiers)
        for agent in agents:
            target = allocations.get(agent.agent_id)
            target_pos = list(target) if target else agent.position.tolist()
            agent.step(env_grid, agents, assigned_target=target_pos)

        total_explored = sum(np.sum(a.local_map != UNEXPLORED) for a in agents)
        coverage = (total_explored / (GRID_WIDTH * GRID_HEIGHT * len(agents))) * 100

        fig, ax = plt.subplots(figsize=(5, 5), facecolor="#0d1117")
        ax.set_facecolor("#0d1117")
        ax.imshow(env_grid, cmap="gray_r", origin="lower", alpha=0.6)

        for i, a in enumerate(agents):
            ax.scatter(
                a.position[0], a.position[1],
                c=colors[i % len(colors)], s=160,
                edgecolors="white", linewidths=1.2,
                label=f"A{a.agent_id} ({a.capability})"
            )

        ax.set_title(
            f"SwarmX Simulation | Step {step + 1}/{max_steps} | Cov: {coverage:.1f}%",
            color="white", fontsize=11, pad=10
        )
        ax.set_xlim(-0.5, GRID_WIDTH - 0.5)
        ax.set_ylim(-0.5, GRID_HEIGHT - 0.5)
        ax.tick_params(colors="#8b949e")
        ax.legend(loc="upper right", fontsize=7, facecolor="#161b22", labelcolor="white")
        ax.grid(True, color="#30363d", linewidth=0.4)

        fpath = os.path.join(frames_dir, f"frame_{step:02d}.png")
        plt.savefig(fpath, dpi=100, bbox_inches="tight", facecolor="#0d1117")
        plt.close(fig)
        frame_paths.append(fpath)

    images = [imageio.imread(p) for p in frame_paths]
    imageio.mimsave("assets/demo.gif", images, duration=0.35, loop=0)

    for p in frame_paths:
        os.remove(p)
    os.rmdir(frames_dir)
    print("Saved assets/demo.gif successfully")


if __name__ == "__main__":
    main()
