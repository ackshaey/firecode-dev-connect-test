# Employee Free Time (Intervals, Hard)
# https://firecode.io/problems/py/employee-free-time?ref=gh

from typing import List

class Solution:
    def employee_free_time(self, schedule: List[List[int]]) -> List[List[int]]:
        intervals = []
        for row in schedule:
            for j in range(0, len(row), 2):
                intervals.append((row[j], row[j + 1]))
        intervals.sort()
        free = []
        latest_end = intervals[0][1]
        for start, end in intervals[1:]:
            if start > latest_end:
                free.append([latest_end, start])
            latest_end = max(latest_end, end)
        return free
