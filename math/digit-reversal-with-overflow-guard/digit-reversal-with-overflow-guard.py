# Digit Reversal with Overflow Guard (Math, Medium)
# https://firecode.io/problems/py/digit-reversal-with-overflow-guard?ref=gh

class Solution:
    def reverse(self, x: int) -> int:
        limit = 2**31 - 1
        sign = -1 if x < 0 else 1
        x = abs(x)
        result = 0
        while x > 0:
            digit = x % 10
            x //= 10
            if result > (limit - digit) // 10:
                return 0
            result = result * 10 + digit
        return sign * result
