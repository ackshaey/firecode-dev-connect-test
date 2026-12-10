# Best Time to Buy and Sell Stock (Array, Easy)
# https://firecode.io/problems/py/best-time-to-buy-and-sell-stock?ref=gh

from typing import List

class Solution:
    def max_profit(self, prices: List[int]) -> int:
        lo = prices[0]
        best = 0
        for p in prices:
            lo = min(lo, p)
            best = max(best, p - lo)
        return best
