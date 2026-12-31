import heapq
import numpy as np
class AStarPlanner:
    @staticmethod
    def heuristic(a, b):
        return abs(a[0] - b[0]) + abs(a[1] - b[1])


class MAPFEngine:
    """
    Multi-Agent Path Finding (MAPF) using Conflict-Based Search (CBS) 
    for collision-free space-time trajectory planning across the swarm.
    """
    @staticmethod
    def space_time_a_star(local_map, start, goal, constraints=None):
        """
        Computes an optimal path in Space-Time (x, y, time) avoiding space-time constraints.
        constraints: set of tuples (x, y, time) that are forbidden.
        """
        if constraints is None:
            constraints = set()

        start = tuple(start)
        goal = tuple(goal)
        
        # Priority queue stores: (f_score, g_score, current_pos_time, path)
        # where current_pos_time is (x, y, t)
        open_set = []
        start_node = (start[0], start[1], 0)
        heapq.heappush(open_set, (AStarPlanner.heuristic(start, goal), 0, start_node, [start_node]))
        
        g_scores = {start_node: 0}
        height, width = local_map.shape if hasattr(local_map, 'shape') else (100, 100)

        while open_set:
            f, current_g, current_node, path = heapq.heappop(open_set)
            x, y, t = current_node

            if (x, y) == goal:
                return path

            # Possible moves: stay in place, up, down, left, right
            moves = [(0, 0), (0, 1), (0, -1), (1, 0), (-1, 0)]
            for dx, dy in moves:
                nx, ny, nt = x + dx, y + dy, t + 1
                
                # Check bounds
                if not (0 <= nx < width and 0 <= ny < height):
                    continue
                
                next_node = (nx, ny, nt)
                if next_node in constraints:
                    continue
                
                # Vertex and edge collision constraints check can be passed via constraints set
                # e.g., edge collision: (nx, ny, t) and (x, y, nt)
                if (nx, ny, nt) in constraints or ((nx, ny, t), (x, y, nt)) in constraints:
                    continue

                new_g = current_g + 1
                if next_node not in g_scores or new_g < g_scores[next_node]:
                    g_scores[next_node] = new_g
                    h = abs(nx - goal[0]) + abs(ny - goal[1])
                    heapq.heappush(open_set, (new_g + h, new_g, next_node, path + [next_node]))

        return None
