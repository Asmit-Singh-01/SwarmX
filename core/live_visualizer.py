import numpy as np
import matplotlib.pyplot as plt
from config import GRID_WIDTH, GRID_HEIGHT, FREE_SPACE, OBSTACLE, UNEXPLORED

class LiveVisualizer:
    """
    Real-time visualization engine for SwarmXplorer, rendering environment grids,
    swarm trajectories, agent states, and frontiers dynamically using matplotlib.
    """
    def __init__(self, environment):
        self.env = environment
        plt.ion()
        self.fig, self.ax = plt.subplots(figsize=(8, 8))
        self.im = None
        self.agent_scatter = None

    def update(self, agents):
        """
        Updates the live plot with the current environment map and agent positions.
        """
        grid = self.env.grid
        if self.im is None:
            self.im = self.ax.imshow(grid, cmap='viridis', origin='lower')
            self.ax.set_title("SwarmXplorer Decentralized Mission Control")
            self.agent_scatter = self.ax.scatter([], [], c='red', s=40, label='Agents')
            self.ax.legend(loc='upper right')
        else:
            self.im.set_data(grid)

        if agents:
            positions = np.array([agent.position for agent in agents])
            self.agent_scatter.offsets = positions

        self.fig.canvas.draw_idle()
        self.fig.canvas.flush_events()
