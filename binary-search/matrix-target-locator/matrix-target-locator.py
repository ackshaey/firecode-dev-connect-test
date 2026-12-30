# Matrix Target Locator (Binary search, Easy)
# https://firecode.io/problems/py/matrix-target-locator?ref=gh

from typing import List

class Solution:
    def search_matrix(self, matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, rows * cols - 1
        while left <= right:
            mid = (left + right) // 2
            value = matrix[mid // cols][mid % cols]
            if value == target:
                return True
            if value < target:
                left = mid + 1
            else:
                right = mid - 1
        return False
