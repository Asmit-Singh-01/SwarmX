import os
import sys
import time
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import imageio.v2 as imageio

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from config import GRID_WIDTH, GRID_HEIGHT, FREE_SPACE, OBSTACLE, UNEXPLORED
from core.robot_agent import RobotAgent
from algos.market_auction import MarketAuction


def build_indoor_grid(h, w):
    grid = np.full((h, w), FREE_SPACE, dtype=int)
    # Indoor walls & rubble pillars (leave doorways open)
    r1 = max(2, h // 4)
    r2 = max(r1 + 4, (3 * h) // 4)
    c1 = max(2, w // 3)
    c2 = max(c1 + 4, (2 * w) // 3)

    grid[r1, 1 : w - 1] = OBSTACLE
    grid[r1, w // 2 - 1 : w // 2 + 2] = FREE_SPACE

    grid[r2, 1 : w - 1] = OBSTACLE
    grid[r2, w // 4 : w // 4 + 2] = FREE_SPACE
    grid[r2, (3 * w) // 4 : (3 * w) // 4 + 2] = FREE_SPACE

    grid[1 : h - 1, c1] = OBSTACLE
    grid[h // 2 - 1 : h // 2 + 1, c1] = FREE_SPACE

    grid[1 : h - 1, c2] = OBSTACLE
    grid[h // 8 : h // 8 + 2, c2] = FREE_SPACE

    grid[0, :] = OBSTACLE
    grid[-1, :] = OBSTACLE
    grid[:, 0] = OBSTACLE
    grid[:, -1] = OBSTACLE
    return grid


def stamp_sensor_footprint(agent, env_grid, radius=3):
    h, w = env_grid.shape
    cx = int(np.clip(round(agent.position[0]), 0, w - 1))
    cy = int(np.clip(round(agent.position[1]), 0, h - 1))
    if agent.local_map.shape != env_grid.shape:
        agent.local_map = np.full((h, w), UNEXPLORED, dtype=int)

    y0, y1 = max(0, cy - radius), min(h, cy + radius + 1)
    x0, x1 = max(0, cx - radius), min(w, cx + radius + 1)
    agent.local_map[y0:y1, x0:x1] = env_grid[y0:y1, x0:x1]


def main():
    t0 = time.perf_counter()
    os.makedirs("assets", exist_ok=True)
    frames_dir = "assets/tmp_frames"
    os.makedirs(frames_dir, exist_ok=True)

    env_grid = build_indoor_grid(GRID_HEIGHT, GRID_WIDTH)
    h, w = env_grid.shape

    starts = [
        (2, 2, "AIR"),
        (2, h - 3, "LAND"),
        (w - 3, 2, "LAND"),
        (w - 3, h - 3, "AIR"),
        (w // 2, 2, "LAND"),
        (w // 2, h - 3, "AIR"),
    ]
    agents = [
        RobotAgent(agent_id=i, start_x=sx, start_y=sy, capability=cap, map_shape=(h, w))
        for i, (sx, sy, cap) in enumerate(starts)
    ]
    for a in agents:
        a.local_map[:] = UNEXPLORED
        stamp_sensor_footprint(a, env_grid, radius=3)

    # Spread frontiers across rooms so agents actually traverse the map
    frontiers = [
        [int(w * 0.2), int(h * 0.5)],
        [int(w * 0.5), int(h * 0.5)],
        [int(w * 0.8), int(h * 0.5)],
        [int(w * 0.25), int(h * 0.85)],
        [int(w * 0.75), int(h * 0.15)],
        [int(w * 0.5), int(h * 0.85)],
    ]
    colors = ["#00d4ff", "#ff6b35", "#2ecc71", "#f1c40f", "#9b59b6", "#ff4757"]
    trails = [[(a.position[0], a.position[1])] for a in agents]

    max_steps = 120
    frame_stride = 4
    frame_paths = []
    free_mask = env_grid == FREE_SPACE
    free_total = max(1, int(np.sum(free_mask)))

    for step in range(max_steps):
        # Rotate active frontiers every 20 steps for multi-room coverage
        phase = (step // 20) % 3
        active_frontiers = [
            [
                int(np.clip((fx + phase * 0.22 * w) % (w - 2) + 1, 1, w - 2)),
                int(np.clip((fy + phase * 0.18 * h) % (h - 2) + 1, 1, h - 2)),
            ]
            for fx, fy in frontiers
        ]
        allocations = MarketAuction.run_auction(agents, active_frontiers)

        for i, agent in enumerate(agents):
            target = allocations.get(agent.agent_id)
            target_pos = list(target) if target else active_frontiers[i % len(active_frontiers)]
            prev_pos = agent.position.copy()
            agent.step(env_grid, agents, assigned_target=target_pos, step_size=1.5)

            # Nudge if stuck on an obstacle corner
            if np.linalg.norm(agent.position - prev_pos) < 0.05:
                fallback = active_frontiers[(i + step) % len(active_frontiers)]
                agent.step(env_grid, agents, assigned_target=fallback, step_size=1.5)

            stamp_sensor_footprint(agent, env_grid, radius=3)
            trails[i].append((float(agent.position[0]), float(agent.position[1])))

        shared_map = np.full((h, w), UNEXPLORED, dtype=int)
        for a in agents:
            seen = a.local_map != UNEXPLORED
            shared_map[seen] = a.local_map[seen]

        explored_free = int(np.sum((shared_map != UNEXPLORED) & free_mask))
        coverage = (explored_free / free_total) * 100.0

        if step % frame_stride == 0 or step == max_steps - 1:
            fig, ax = plt.subplots(figsize=(5.5, 5.5), facecolor="#0d1117")
            ax.set_facecolor("#0d1117")

            # Layer 1: obstacles, Layer 2: explored map shading
            vis = np.zeros((h, w, 3), dtype=float)
            vis[:, :] = [0.07, 0.09, 0.12]
            vis[shared_map != UNEXPLORED] = [0.16, 0.28, 0.34]
            vis[env_grid == OBSTACLE] = [0.78, 0.82, 0.88]

            ax.imshow(vis, origin="lower")

            for i, a in enumerate(agents):
                xs = [p[0] for p in trails[i][-25:]]
                ys = [p[1] for p in trails[i][-25:]]
                ax.plot(xs, ys, color=colors[i % len(colors)], linewidth=1.3, alpha=0.75)
                ax.scatter(
                    a.position[0],
                    a.position[1],
                    c=colors[i % len(colors)],
                    s=110,
                    edgecolors="white",
                    linewidths=1.0,
                    label=f"A{a.agent_id} ({a.capability})",
                )

            ax.set_title(
                f"SwarmX Indoor Scout | Step {step + 1}/{max_steps} | Cov: {coverage:.1f}%",
                color="white",
                fontsize=10,
                pad=10,
            )
            ax.set_xlim(-0.5, w - 0.5)
            ax.set_ylim(-0.5, h - 0.5)
            ax.tick_params(colors="#8b949e", labelsize=8)
            ax.legend(loc="upper right", fontsize=6.5, facecolor="#161b22", labelcolor="white")

            fpath = os.path.join(frames_dir, f"frame_{step:03d}.png")
            plt.savefig(fpath, dpi=100, bbox_inches="tight", facecolor="#0d1117")
            plt.close(fig)
            frame_paths.append(fpath)

    images = [imageio.imread(p) for p in frame_paths]
    imageio.mimsave("assets/demo.gif", images, duration=0.14, loop=0)

    for p in frame_paths:
        os.remove(p)
    os.rmdir(frames_dir)

    elapsed = time.perf_counter() - t0
    avg_step_ms = (elapsed / max_steps) * 1000.0
    print(f"BENCHMARK | agents={len(agents)} steps={max_steps} total_s={elapsed:.2f} avg_step_ms={avg_step_ms:.2f} coverage={coverage:.1f}%")


if __name__ == "__main__":
    main()
