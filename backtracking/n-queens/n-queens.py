# N-Queens (Backtracking, Hard)
# https://firecode.io/problems/py/n-queens?ref=gh

from typing import List

class Solution:
    def solve_n_queens(self, n: int) -> List[List[str]]:
        solutions = []
        board = []
        columns, down_right, down_left = set(), set(), set()
        def place(row):
            if row == n:
                solutions.append(board[:])
                return
            for col in range(n):
                if (col in columns or row - col in down_right
                        or row + col in down_left):
                    continue
                columns.add(col)
                down_right.add(row - col)
                down_left.add(row + col)
                board.append("." * col + "Q" + "." * (n - col - 1))
                place(row + 1)
                board.pop()
                columns.remove(col)
                down_right.remove(row - col)
                down_left.remove(row + col)
        place(0)
        return solutions
