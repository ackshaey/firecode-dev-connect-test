# Efficient Manhattan Connectivity (Minimum spanning tree, Medium)
# https://firecode.io/problems/py/efficient-manhattan-connectivity?ref=gh

from typing import List

class Solution:
    def min_cost_connect_points(self, points: List[List[int]]) -> int:
        n = len(points)
        cost = [float("inf")] * n
        cost[0] = 0
        remaining = set(range(n))
        total = 0
        while remaining:
            point = min(remaining, key=lambda i: cost[i])
            remaining.remove(point)
            total += cost[point]
            x, y = points[point]
            for i in remaining:
                distance = abs(x - points[i][0]) + abs(y - points[i][1])
                cost[i] = min(cost[i], distance)
        return total
