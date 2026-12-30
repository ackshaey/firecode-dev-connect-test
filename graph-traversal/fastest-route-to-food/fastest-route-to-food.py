# Fastest Route to Food (Graph traversal, Easy)
# https://firecode.io/problems/py/fastest-route-to-food?ref=gh

from typing import List
from collections import deque

class Solution:
    def get_food(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = deque()
        visited = set()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "*":
                    queue.append((r, c, 0))
                    visited.add((r, c))
        while queue:
            r, c, steps = queue.popleft()
            if grid[r][c] == "#":
                return steps
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] != "X"
                        and (nr, nc) not in visited):
                    visited.add((nr, nc))
                    queue.append((nr, nc, steps + 1))
        return -1
