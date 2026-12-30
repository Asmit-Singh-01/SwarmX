import matplotlib.pyplot as plt
import numpy as np
from config import GRID_WIDTH, GRID_HEIGHT, FREE_SPACE, OBSTACLE, UNEXPLORED

class LiveVisualizer:
    """
    Real-time visualization engine for SwarmXplorer simulation environments,
    displaying agent positions, exploration status, frontiers, and live metrics.
    """
    def __init__(self, width=GRID_WIDTH, height=GRID_HEIGHT):
        self.width = width
        self.height = height
        self.fig, self.ax = plt.subplots(figsize=(8, 8))
        plt.ion()

    def update_display(self, global_map, agents, frontiers=None):
        """
        Renders the current state of the global occupancy grid and swarm agents.
        """
        self.ax.clear()
        
        # Display map
        self.ax.imshow(global_map, cmap='gray_r', origin='lower', extent=[0, self.width, 0, self.height])

        # Plot frontiers if present
        if frontiers:
            fx = [f[0] for f in frontiers]
            fy = [f[1] for f in frontiers]
            self.ax.scatter(fx, fy, c='blue', s=10, label='Frontiers', alpha=0.6)

        # Plot agents
        if agents:
            ax_coords = [a.position[0] for a in agents]
            ay_coords = [a.position[1] for a in agents]
            self.ax.scatter(ax_coords, ay_coords, c='red', s=40, marker='o', label='Swarm Agents')

        self.ax.set_xlim(0, self.width)
        self.ax.set_ylim(0, self.height)
        self.ax.set_title("SwarmXplorer Live Telemetry")
        self.ax.legend(loc='upper right')
        plt.draw()
        plt.pause(0.001)

    def close(self):
        plt.ioff()
        plt.close(self.fig)
