# Largest Contiguous Land Mass (Graph traversal, Easy)
# https://firecode.io/problems/py/largest-contiguous-land-mass?ref=gh

from typing import List

class Solution:
    def max_area_of_island(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        def area(r, c):
            if r < 0 or r == rows or c < 0 or c == cols or grid[r][c] == 0:
                return 0
            grid[r][c] = 0
            return (1
                    + area(r + 1, c)
                    + area(r - 1, c)
                    + area(r, c + 1)
                    + area(r, c - 1))
        best = 0
        for r in range(rows):
            for c in range(cols):
                best = max(best, area(r, c))
        return best
