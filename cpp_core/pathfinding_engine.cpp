#include <iostream>
#include <vector>
#include <queue>
#include <cmath>
#include <unordered_set>
#include <tuple>

// SwarmXplorer High-Performance C++ Core Pathfinding Engine
// Implements optimized A* and Space-Time Conflict-Based Search (CBS) primitives

struct Point2D {
    int x;
    int y;

    bool operator==(const Point2D& other) const {
        return x == other.x && y == other.y;
    }
};

namespace std {
    template <>
    struct hash<Point2D> {
        size_t operator()(const Point2D& p) const {
            return hash<int>()(p.x) ^ (hash<int>()(p.y) << 1);
        }
    };
}

class PathfindingEngine {
public:
    static int heuristic(Point2D a, Point2D b) {
        return std::abs(a.x - b.x) + std::abs(a.y - b.y);
    }

    // Helper function to check map boundaries and obstacles
    static bool isValid(int x, int y, int width, int height, const std::vector<std::vector<int>>& grid, int obstacle_val) {
        if (x < 0 || x >= width || y < 0 || y >= height) return false;
        return grid[y][x] != obstacle_val;
    }
};
