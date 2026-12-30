# Minimum Knight Moves (Graph traversal, Medium)
# https://firecode.io/problems/py/minimum-knight-moves?ref=gh

from collections import deque

class Solution:
    def min_knight_moves(self, x: int, y: int) -> int:
        jumps = [(1, 2), (2, 1), (2, -1), (1, -2),
                 (-1, -2), (-2, -1), (-2, 1), (-1, 2)]
        distance = {(0, 0): 0}
        queue = deque([(0, 0)])
        while queue:
            cx, cy = queue.popleft()
            if cx == x and cy == y:
                return distance[(cx, cy)]
            for dx, dy in jumps:
                nx, ny = cx + dx, cy + dy
                if (nx, ny) not in distance:
                    distance[(nx, ny)] = distance[(cx, cy)] + 1
                    queue.append((nx, ny))
