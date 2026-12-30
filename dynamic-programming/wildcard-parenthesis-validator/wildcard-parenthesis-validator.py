# Wildcard Parenthesis Validator (Dynamic programming, Medium)
# https://firecode.io/problems/py/wildcard-parenthesis-validator?ref=gh

class Solution:
    def check_valid_string(self, s: str) -> bool:
        low = 0
        high = 0
        for char in s:
            if char == "(":
                low += 1
                high += 1
            elif char == ")":
                low -= 1
                high -= 1
            else:
                low -= 1
                high += 1
            if high < 0:
                return False
            low = max(low, 0)
        return low == 0
