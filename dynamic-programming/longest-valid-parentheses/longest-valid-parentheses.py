# Longest Valid Parentheses (Dynamic programming, Hard)
# https://firecode.io/problems/py/longest-valid-parentheses?ref=gh

class Solution:
    def longest_valid_parentheses(self, s: str) -> int:
        stack = [-1]
        longest = 0
        for i, c in enumerate(s):
            if c == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    longest = max(longest, i - stack[-1])
        return longest
