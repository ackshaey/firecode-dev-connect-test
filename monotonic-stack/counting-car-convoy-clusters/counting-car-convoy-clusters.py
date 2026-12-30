# Counting Car Convoy Clusters (Monotonic stack, Medium)
# https://firecode.io/problems/py/counting-car-convoy-clusters?ref=gh

from typing import List

class Solution:
    def car_fleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)
        fleets = 0
        last_time = 0
        for pos, spd in cars:
            time = (target - pos) / spd
            if time > last_time:
                fleets += 1
                last_time = time
        return fleets
