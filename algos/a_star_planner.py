import heapq
import numpy as np
from config import GRID_WIDTH, GRID_HEIGHT, OBSTACLE


class AStarPlanner:
    @staticmethod
    def heuristic(a, b):
        return abs(int(a[0]) - int(b[0])) + abs(int(a[1]) - int(b[1]))

    @classmethod
    def plan_path(cls, grid, start, goal):
        """Computes optimal obstacle-free path from start to goal using A*."""
        grid = np.asarray(grid)
        height, width = grid.shape[:2]

        start = (int(round(start[0])), int(round(start[1])))
        goal = (int(round(goal[0])), int(round(goal[1])))

        if start == goal:
            return [start]

        neighbors = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        open_set = []
        heapq.heappush(open_set, (0, start))

        came_from = {}
        g_score = {start: 0}
        f_score = {start: cls.heuristic(start, goal)}

        while open_set:
            _, current = heapq.heappop(open_set)

            if current == goal:
                path = []
                while current in came_from:
                    path.append(current)
                    current = came_from[current]
                path.append(start)
                return path[::-1]

            for dx, dy in neighbors:
                nx, ny = current[0] + dx, current[1] + dy
                if 0 <= nx < width and 0 <= ny < height:
                    if grid[ny, nx] == OBSTACLE:
                        continue
                    neighbor = (nx, ny)
                    tentative_g = g_score[current] + 1
                    if tentative_g < g_score.get(neighbor, float("inf")):
                        came_from[neighbor] = current
                        g_score[neighbor] = tentative_g
                        f_score[neighbor] = tentative_g + cls.heuristic(neighbor, goal)
                        heapq.heappush(open_set, (f_score[neighbor], neighbor))

        return None
