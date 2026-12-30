# Stock Trade Strategy with Mandatory Pause (Dynamic programming, Medium)
# https://firecode.io/problems/py/stock-trade-strategy-with-mandatory-pause?ref=gh

from typing import List

class Solution:
    def max_profit(self, prices: List[int]) -> int:
        hold = -prices[0]
        sold = 0
        free = 0
        for price in prices[1:]:
            new_hold = max(hold, free - price)
            new_sold = hold + price
            new_free = max(free, sold)
            hold, sold, free = new_hold, new_sold, new_free
        return max(sold, free)
