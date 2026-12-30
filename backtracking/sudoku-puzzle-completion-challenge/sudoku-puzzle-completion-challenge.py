# Sudoku Puzzle Completion Challenge (Backtracking, Hard)
# https://firecode.io/problems/py/sudoku-puzzle-completion-challenge?ref=gh

from typing import List

class Solution:
    def solve_sudoku(self, board: List[List[str]]) -> List[List[str]]:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [set() for _ in range(9)]
        empty = []
        for r in range(9):
            for c in range(9):
                digit = board[r][c]
                if digit == ".":
                    empty.append((r, c))
                else:
                    rows[r].add(digit)
                    cols[c].add(digit)
                    boxes[r // 3 * 3 + c // 3].add(digit)
        def solve(i):
            if i == len(empty):
                return True
            r, c = empty[i]
            b = r // 3 * 3 + c // 3
            for digit in "123456789":
                if digit in rows[r] or digit in cols[c] or digit in boxes[b]:
                    continue
                board[r][c] = digit
                rows[r].add(digit)
                cols[c].add(digit)
                boxes[b].add(digit)
                if solve(i + 1):
                    return True
                board[r][c] = "."
                rows[r].remove(digit)
                cols[c].remove(digit)
                boxes[b].remove(digit)
            return False
        solve(0)
        return board
