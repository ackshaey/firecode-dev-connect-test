# Generate Parentheses (Recursion, Medium)
# https://firecode.io/problems/py/generate-parentheses?ref=gh

from typing import Set

class Solution:
    def generate_parentheses(self, n: int) -> Set[str]:
        result = set()
        def backtrack(path, open_count, close_count):
            if len(path) == 2 * n:
                result.add(path)
                return
            if open_count < n:
                backtrack(path + "(", open_count + 1, close_count)
            if close_count < open_count:
                backtrack(path + ")", open_count, close_count + 1)
        backtrack("", 0, 0)
        return result
