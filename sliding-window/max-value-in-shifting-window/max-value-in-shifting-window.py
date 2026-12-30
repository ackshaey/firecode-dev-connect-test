# Max Value in Shifting Window (Sliding window, Hard)
# https://firecode.io/problems/py/max-value-in-shifting-window?ref=gh

from collections import deque
from typing import List

class Solution:
    def max_sliding_window(self, nums: List[int], k: int) -> List[int]:
        result = []
        window = deque()
        for i in range(len(nums)):
            if window and window[0] <= i - k:
                window.popleft()
            while window and nums[window[-1]] <= nums[i]:
                window.pop()
            window.append(i)
            if i >= k - 1:
                result.append(nums[window[0]])
        return result
