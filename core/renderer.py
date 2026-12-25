import numpy as np
import matplotlib.pyplot as plt
from config import FREE_SPACE, UNEXPLORED, OBSTACLE

class SwarmRenderer:
    """
    Real-time visualization engine for SwarmXplorer environments, agents, paths, and frontiers.
    """
    @staticmethod
    def render_state(grid, agents, frontiers=None):
        """
        Renders the grid map, active agents, and current exploration frontiers using matplotlib.
        """
        fig, ax = plt.subplots(figsize=(8, 8))
        
        # Map grid to displayable format
        # UNEXPLORED: 0.5, FREE_SPACE: 1.0, OBSTACLE: 0.0
        display_grid = np.zeros_like(grid, dtype=float)
        display_grid[grid == UNEXPLORED] = 0.5
        display_grid[grid == FREE_SPACE] = 1.0
        display_grid[grid == OBSTACLE] = 0.0

        ax.imshow(display_grid, cmap='gray', origin='lower')

        if frontiers:
            fx = [f[0] for f in frontiers]
            fy = [f[1] for f in frontiers]
            ax.scatter(fx, fy, c='cyan', s=10, label='Frontiers', marker='x')

        if agents:
            ax.scatter(
                [a.position[0] for a in agents],
                [a.position[1] for a in agents],
                c='red',
                s=30,
                label='Agents',
                marker='o'
            )

        ax.set_title("SwarmXplorer Real-Time Telemetry")
        ax.legend(loc='upper right')
        plt.draw()
        plt.pause(0.001)
        plt.close(fig)
